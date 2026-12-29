# P05 · Absolute quantum mechanics

**Status** · Proposed work in progress. No claim has received a signed
different-model review. This directory is the entire write scope.

## Ledger

| Milestone | Evidence | Gaps |
| --- | --- | --- |
| 0 · Initial brief recorded | This ledger | No theorem proposed yet. All earlier proofs and experiments remain untrusted. |

## Target and interfaces

Characterize the field-independent theory by a universal property. Derive
comparison axioms, natural amplitudes, positive processes, control, states,
discard, tensor, sums, centre, base change and effective descent. Distinguish
the physical predictions of competing comparisons. Test arithmetic symmetry
breaking and the precise sense of the field with one element. Coordinate
conditional inputs and outputs with P01, P04, P07 and P11.

## Restart

Read the shared instructions, brief, interfaces and P05 card as they appear.
Read programme chapters 01, 02, 03, 06, 08 and 14. Record the comparison
categories, the required physical operations and the first falsification
tests. No alphabet padding or fixed-dimension stability is assumed.
Use P05.n claim identifiers, hierarchical proofs, direct source checks and
path-scoped commits under the common commit lock. Run local validation and
the shared tests when installed.

## 2026-12-29 16:44 UTC · First obligation

**Proposed target.** For a variable anonymous register and a fixed visible
control, compute the category of families on all finite tensor powers that
respect change of laboratory. Find a presentation by exchange, control and
discard with a universal property on all powers and maps. Separate the
laboratory and coefficient variables. A comparison of finite sets, an
isometry of Hilbert spaces and a homomorphism of scalar rings are three
different inputs. Determine which are forced by which tests.

**Inputs.** Conditionally take the copy, coherent comparison and discard
protocols described in programme §§2–3. Supply arbitrary finite complex
Hilbert carriers and finite controls for the physical model. Vary scalar
rings separately for the algebraic one. No inherited claims are used.

**Outputs sought.** P01 receives comparison and gauge laws. P04 receives
all-ancilla positivity, normalization and discrimination tests. P07 receives
exchange projectors with their scalar assumptions. P11 receives change of
coefficients and an effective descent test. Adjust these adapters to the
installed contracts.

**First test.** Compare anonymous unitary covariance alone with the rule
that an unused orthogonal summand has no observable effect on a supported
input. Try to derive all isometries from the latter. Classify compatible
positive Choi matrices after restricting outputs to the support of each
input. Check how complex amplitudes, normalization and the Bell sector
change if either rule is omitted.

The first ledger commit was dfb612b. The current brief requests explicit
file lists inside the lock. All subsequent commits list the relevant paths.
## 2026-12-29 16:48 UTC · Comparison test

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.1 v1, maximal comparisons](comparisons.md#p051--maximal-comparison-class-from-two-readings) | None | Pair and oriented triple readings on all preparations force isometries modulo phase. Two-positivity can replace orientation. | Sparse preparations require extra hypotheses. Maximality is a choice. |

Read AGENTS, BRIEF, INTERFACES v1, workflow notation and programme §§1–4,
6–8, 11, 14. No external theorem imported. Shared tests had not appeared
at the first two commits. Next prove an independent spectator criterion,
then classify graded positive families by evaluating a block with distinct
labels. The key test is positivity of that coefficient block with all
control indices present. The first typed ledger revision is f650a89.
## 2026-12-29 16:50 UTC · Supported descent

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.2 v1, exact comparison criterion](support.md#p052--exact-comparison-criterion) | None | Under local unitary covariance, equality of supported readings and total mass extends uniquely to all sizes iff every dimension tail of the link graph is connected, uniformly over all arities. | Unbounded finite sizes, full support tests and charged lifts for coherent sums. |

P05.1 is at d081e70. The P05 card and P04/P07 contracts are now installed
and read. P05.2 gives the first decisive result, including a zero-versus-one
instrument on a split tail. Next classify all compatible amplitudes and
positive maps including coherent superpositions of different wire counts.
Tests are run during commits when present. No claim has been reviewed.
## 2026-12-29 16:52 UTC · Stable amplitudes

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.3 v1](amplitudes.md#p053--stable-pairing-lemma-and-amplitude-presentation) | P05.2 definitions, or its theorem for linked sites at 523e0ea | All finite graded amplitudes, stable pairing lemma and finite rank kernel equations. | Complex, linear and referenced. Physical normalization remains separate. |

The full programme and P11 contract have appeared and are read. Next
rearrange the four groups of indices of a linear process, isolate the
pairings that violate support, and test the surviving coefficient arrays
for CP. Research comparisons downloaded to scratch carry no proof step.
## 2026-12-29 16:53 UTC · Open process normal form

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.4 v1](processes.md#p054--normal-form-with-all-charge-coherences) | P05.3 v1 at fa9e531, P05.2 on linked sites | All linear state-direction maps natural under isometries are simultaneous suffix orbits of two permutations. A single rank bounded by the maximum input degree extracts the full arrays. | CP and normalization require further tests. |

Check the suffix convention in P05.4 ⟨1⟩6 on a mixed-charge example.
Next exploit its principal submatrix to prove the CP criterion and
separate positivity without external ancillas. Then prove an affine
universal property with an explicit converse for the environmental gauge.
## 2026-12-29 16:55 UTC · Sharp ancillary test

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.5 v1](positivity.md#p055--complete-positivity-dilation-and-a-sharp-finite-test) | P05.4 v1 at 3199bfc, P05.3 v1 at fa9e531 | CP iff all common-loss matrices are PSD. Exact rank test for k-positivity. The sharp worst-case ancilla bound over all inputs is the vacuum output dimension, at least one. | Sizes unbounded, normalization separate. |

The first shared test run passed all 4 tests at 3199bfc. The next
obligation is the full fibre of dilations and its universal property.
Check whether the cyclic $S_r$-span of the coefficient columns gives the
minimum environment multiplicities, and whether allowing projection
sectors makes the minimum intrinsic.
## 2026-12-29 16:56 UTC · All dilation gauges

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.6 v1](environment.md#p056--dilation-fibre-and-minimal-projection-sector) | P05.3–5 at fa9e531, 3199bfc, e471c4f | Exact fibre of equivariant embeddings into regular modules, common enlargement and minimal projection environment. | Uniform across dimensions, no assertion of pointwise minimality. |

All 11 shared tests passed at e471c4f. The next proof should turn the
common enlargement into a universal mapping property with an explicit
target category and transformations. Include trace constraints, coherent
conditioning and causal completion. No review yet.
## 2026-12-29 16:58 UTC · Universal discard

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.7 v1](discard.md#p057--free-environment-extension-and-causal-reflection) | P05.2–6 at 523e0ea, fa9e531, 3199bfc, e471c4f, c4c06cd | Universal monoidal extension along environment discard for all, contractive and causal arrows. Natural transformations included. | Relies on complex CP dilation and common enlargement. |

The full snapshot passed at 2a7f714 including P05.6. Updated shared
instructions require all pre-commit unit tests and post-commit workflow
checks, now applied systematically. Next give the finite normalization and
implementation theorem, the Bell discriminator and the comparison using
channels, then the universal coefficient theory.
## 2026-12-29 16:59 UTC · Direct source checks

[Pinned comparison sources](sources.md) separate cycles, ordinary affine
reflection and two one-element conventions from the proofs above. The
workflow check for P05.7 passed at 6cd81a7, with 20 unit tests before
commit. Restart at finite physical implementation. The coefficient-free
presentation will need to distinguish permutations of wires from
permutations of basis vectors.
## 2026-12-29 17:00 UTC · Physical compilation

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.8 v1](instruments.md#p058--exact-control-compiler-and-finite-probability-test) | P05.3, P05.5, P05.7 at fa9e531, e471c4f, 6cd81a7 | Regular control circuit, exact heralding scale, trace test, successive failures and additive event error bound. | Visible control unitaries, routing, controlled swaps and Born readout supplied. |

[Pinned sources](sources.md) at 2688152. Next test the exchange Bell sector,
then contrast comparison by every channel with the supported site. No
hardware locality follows yet.
## 2026-12-29 17:02 UTC · Sharp exchange Bell law

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.9 v1](bell.md#p059--logical-controls-and-sharp-three-copy-heralding) | P05.3–5 at fa9e531, 3199bfc, e471c4f and P05.8 at 73177ed | All logical matrix sizes. Verified proposed sign test. Joint logical reset increases success by four at CHSH $2\sqrt2$ and is optimal in the stated input class. | Independent carriers, fixed mixed input, three wires each, joint control before settings, no retained shared quantum control. |

The full P05.8 snapshot passed with 26 tests. Next prove the comparison
by all channels and the exact way in which its prediction differs.
Check the sign and reset effects independently in small exact matrices
after the general arguments. No signed review.
## 2026-12-29 17:03 UTC · Spectator-stable comparison classes

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.10 v1](noise.md#p0510--one-noisy-comparison-forces-the-channel-alternative) | P05.4–5 at 3199bfc, e471c4f and discriminator P05.9 at 24c4b59 | Adjoining any one nonisometric channel with arbitrary spectators already yields the all-channel calculus of ordered selections. | Homogeneous powers, all isometries, stability on combined anonymous carriers. |

The Bell proof snapshot 24c4b59 passed with 26 tests. P05.10 answers
the channel alternative. Next derive absolute coefficients from the
free permutation category and test universal scalar extension on rings,
semirings and field-only inputs. Return to the smaller alphabet and
Fourier sites as distinct hypotheses.
## 2026-12-29 17:06 UTC · Coefficient-free presentation

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.11 v1](universal.md#p0511--universal-pure-realization-on-objects-and-comparisons) | None for the theorem. Complex adapters P05.3 at fa9e531 and P05.7 at 6cd81a7 | The permutation groupoid represents a wire. Its additive involutive semiring completion represents a scalar homomorphism and a wire, with all transformations, projection completion and coherent change of coefficients. | Symmetric exchange and additive controls in the target. No arbitrary positive structure inferred. |

Tests and workflow passed at f457a73. Next classify all control-preserving
equivalences before and after splitting sectors, then prove a converse
from naturality over the full coefficient site including scalar extensions.
## 2026-12-29 17:07 UTC · Equivalence ambiguity

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.12 v1](equivalences.md#p0512--scalar-change-and-the-control-line-ambiguity) | P05.11 at 104c739. Mixed adapter P05.7–8 at 6cd81a7, 73177ed | Scalar isomorphism on free amplitudes. The entire ambiguity after projection completion is a unitary invertible control line. A real algebraic order-two example survives before base change. | Marked coherent and dagger structure. No unmarked mixed classification. |

The full workflow passed at 104c739, 27 unit tests. Next prove the
centre on pure and mixed theories and the scalar-extension converse over
all involutive semirings. The nontrivial control line is also a test of
the later descent construction.
## 2026-12-29 17:09 UTC · Centres

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.13 v1](centre.md#p0513--centres-before-and-after-discard) | P05.11 at 104c739, P05.4–5 at 3199bfc, e471c4f and P05.7 at 6cd81a7 | Pure class-function centres. Mixed centres are exactly positive semidefinite charge-difference kernels. Monoidal part consists of common phase characters. | Natural transformations of the identity. Requires coherent sums for the mixed classification. |

The full snapshot passed at b541b03. Next prove the coefficient-site
converse using formal scalar extension and split isometries, with a
separate test of the boundary for noncancellative coefficients.
## 2026-12-29 17:11 UTC · Coefficient-site converse

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.14 v1](base-change.md#p0514--converse-for-the-coefficient-site) | P05.11 definitions at 104c739, P05.4 indices at 3199bfc | Every involutive semiring yields exactly the absolute amplitudes after scalar-extension tests. For every additively cancellative base including all rings the linear state families are exactly simultaneous suffix orbits. Arbitrary scalar changes on presentations. | All stages, no finite-field-only test, no positivity inferred. |

Shared suite and workflow pass at 1ea0fbb. Next attack the characteristic
two obstruction to uniform positive realizations. A swap functional
has alternating off-diagonal entries in its process matrix but the orbit
projection of a uniform Gram factorization must add those two entries.
After that, test noncancellative coefficients and effective descent.
## 2026-12-29 17:13 UTC · Positivity over all involutive fields

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.15 v1](gram.md#p0515--uniform-gram-criterion-and-complete-field-dichotomy) | P05.14 at c42f357, P05.4 indices at 3199bfc | Orbit Gram test for any semiring. Pointwise complete Gram positivity agrees with a uniform dilation on all fields except exactly characteristic two with trivial involution. Full obstruction and a two-outcome witness there. | Algebraic Gram convention. No real probability assigned to finite fields. |

Tests and workflow passed at c42f357. Next understand noncancellative
base operations. Then prove effective descent for amplitudes, processes,
projection sectors and all compatible coefficient changes, distinguishing
pointwise positivity from descent of a witness.
## 2026-12-29 17:15 UTC · Reduction without cancellation

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.16 v1](residual.md#p0516--reduction-to-balanced-partitions-of-discarded-slots) | P05.14 at c42f357 | Over every involutive semiring, retained ket and bra slots are selected by two injections. The remaining data are unique tables on balanced partitions of discarded slots. | Reduction to the residual invariance equation (I). |

The snapshot at 8154aa7 passed with 27 unit tests. Next prove the finite
scalar criterion for (I). Use the additive group completion on mixed
colour terms, then disjoint splits of one colour. Homogeneous identities
modulo sum of weights one require stabilization. Check that the stabilizer
can always be a multiple of the unsplit coefficient.
## 2026-12-29 17:18 UTC · All semiring linear operations

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.17 v1](partition-test.md#p0517--exact-finite-scalar-reduction) | P05.16 at 58fd863, P05.14 at c42f357. Failure adapter P05.15 at 8154aa7 | Finite scalar equations with existential additive stabilizers are equivalent to the full invariant-table tests. A capped semiring has extra pointwise Gram operations. | No general decision claim for arbitrary semiring presentations. |

The full snapshot passed at 58fd863 with 27 unit tests. Next prove that
every first failure of the permutation presentation occurs at a prime
loss, then check the scalar criterion independently on small examples.
## 2026-12-29 17:19 UTC · First exceptional loss

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.18 v1](prime-loss.md#p0518--first-exceptional-loss-is-prime-with-sharp-examples) | P05.16–17 at 58fd863, 2412d77 | Exact additive prime criterion for failure of permutation sums at any arity. Least exceptional loss is prime and every prime occurs. | Linear state families, all stages. |

Shared suite and workflow pass at 2412d77. Next build exact local
diagnostics of the principal blocks, Gram obstruction, Bell laws and
semiring exceptions. Then attack effective descent and the missing
physical inputs. No proof is reviewed.
## 2026-12-29 17:20 UTC · Independent diagnostics

[diagnostics.py](diagnostics.py) is a standard-library exact finite check.
Run with

```sh
python3 -B research/phases/05-absolute/astra/diagnostics.py
```

Seven tests passed. They compare explicit mixed-degree environment
entries and orbit sums through grade four, both failures in P05.8, the
integer sign projector and logical weights at five size pairs through
$(3,3)$, spectator traces through degree five, swap Gram factors through
size five, and the prime threshold split equations through prime eleven.
All 75, 2 and 102 split pairs over the capped semiring at $(1,3),(2,2)$
and $(2,3)$ pass. The same multiset rule fails over the two-element field
for ket columns $(0,1),(1,1)$ and bra columns $(1,1),(1,0)$. These
tests use integers, finite quotients and rational arithmetic. They do
not exhaust coefficient extensions, the universal quantifiers or circuit
synthesis, and no diagnostic discharges a proof premise.

The workflow and 27 shared tests passed at 5a079ee. Next prove effective
descent on coefficient covers with all overlap arrows and scalars. Retain
the difference between gluing a process and gluing its presentation.
## 2026-12-29 17:24 UTC · Effective coefficient descent

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.19 v1](descent.md#p0519--effective-linear-descent-and-the-sharp-ring-boundary) | None. [S5](sources.md#s5--descent-of-modules) is a direct source comparison. | Full semimodule descent by finite linear systems. Over rings this is the sharp universal cover condition already on the scalar amplitude unit after base change. | No maximality claim for semiring covers. |

All seven diagnostics and the shared checks passed through 10b10ee.
The next step is effective descent of projection sectors, using dual
bases and Hermitian forms, and the obstruction for the free charts.
Then compare the smallest descent-closed positive calculus with a
positive retraction condition that avoids losing real order.
## 2026-12-29 17:26 UTC · Effective systems and sectors

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.20 v1](sectors.md#p0520--hermitian-descent-completion) | P05.19 at b784f85 and P05.11 at 104c739 | Descent completion of the projection charts is finite projective nonsingular Hermitian modules over the symmetric group algebras. Includes induction tensor, unitary overlaps, all maps and the exact smaller image. | Can lose definite positivity. A negative line is locally standard even over a field. |

Shared suite and workflow pass at b784f85. Next glue the state-map calculus
and prove what happens to positivity, including the split double as a
universal collapsing test and the need for positive reflection on covers.
## 2026-12-29 17:29 UTC · Exact positivity failure

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.21 v1](local-positivity.md#p0521--exact-local-image-of-the-gram-cones) | P05.14–16 at c42f357, 8154aa7, 58fd863. P05.19–20 at b784f85, 615f31e. Contrast P05.17 at 2412d77 | After unrestricted covers the locally uniform positive maps are exactly Hermitian orbit maps. Local pointwise positivity is exactly Hermiticity. Even a normalized two-branch scalar instrument can fail descent. | Operational equality of local maps omits the witness and order. |

Shared suite and workflow pass at 615f31e. Next derive a positive cover
criterion using finite Gram systems. For an anisotropic base ring test
necessity by a square-zero extension of the degree-two part of a graded
coefficient algebra. This may reduce every universal positive descent
test to scalar order after base change.
## 2026-12-29 17:31 UTC · Sharp positive cover repair

| Claim and proof | Dependencies | Proposed output | Boundary |
| --- | --- | --- | --- |
| [P05.22 v1](positive-covers.md#p0522--universal-positivity-detection-from-scalar-tests) | P05.19–21 at b784f85, 615f31e, 2d1a330. P05.15 at 8154aa7 | HGram covers descend sectors and both positive calculi over every semiring. At an anisotropic ring base this is necessary already for scalar norm reflection after finite free changes. For finite presentations it amounts to a unital completely Gram-positive retraction. | Necessity from scalar tests uses anisotropy and allows nonreduced stages. |

Shared suite and workflow pass at 2d1a330. Next complete the adapter
from free coefficient probes to all finite projective Hermitian carriers,
then derive the symmetric and alternating sectors and the operational
field and Born boundaries. Revisit the universal tests for other bases.
## 2026-12-29 17:33 UTC · Owner stop handoff

**Stopped on instruction. P05 remains Open. All P05.1–22 are Proposed,
incomplete as a programme and unreviewed.** Last completed proof draft
[P05.22](positive-covers.md#p0522--universal-positivity-detection-from-scalar-tests)
at 33cbddd, through ⟨1⟩5 and QED. The 27 shared tests and complete
workflow passed there. The seven independent exact diagnostics at
10b10ee passed earlier. No push, delegation or review.

**Exact restart point, incomplete.** P05.14–18 classify comparison on
finite free anonymous carriers over all scalar extensions. P05.20–22
concern gluing the system objects and arrows on these charts. I had
started asking whether a non-orbit balanced residual table of P05.16–17
necessarily extends to every finite projective nonsingular Hermitian
anonymous carrier. No implication or counterexample established. In
split coordinates test whether the residual functional satisfies
$\ell_m(U^{\otimes r}\otimes N^{\otimes r})=
\ell_n(p^{\otimes r}\otimes(p^t)^{\otimes r})$ for rectangular $U,N$
with $p=N^tU=p^2$, $Up=U$, $pN^t=N^t$. P05.16 proves only the free
comparison case $p=1$. A retract over a semiring need not have an
additive orthogonal complement. Unchecked scratch candidate for testing
that gap was a zero together with tagged field elements $(1,a)$,
$a\in\mathbb F_p$, retaining the tag under sums and products of tagged
elements. No claims about this candidate.

**Other remaining obligations.** The exact smaller alphabet/Fourier
sites, a dedicated symmetric/alternating and modular replacement adapter
to P07, precise one-element corollary, derivability of the scalar,
probability and locality assumptions, and external joins to P01, P04,
P07 and P11 remain unfinished. P05.22's converse uses anisotropy.
Sources are pinned in [sources](sources.md). No source files or private
scratch are part of the checkout. Resume only on new instruction.
