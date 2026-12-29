# P02 · Operational reconstruction over finite rings

Opened 2026-12-29 16:43 UTC on shared main. P02 Astra owns this directory.
**Proposed only.** No claim has received signed independent review by a
different model. No other phase theorem is assumed proved.

## Target and contract in preparation

Given anonymous maximal projective measurements on a finite complex
register, exact complex cycle data and independently testable physical
interfaces, recognize and invert all finite commutative unital ring devices.
Include the zero ring, all nilpotents and mixed characteristic. No
multiplication table, polarization, chosen basis, field or generating
character can be input. Recover maps contravariantly for affine schemes,
with coherent weights, symmetries, thickenings and correspondences. Test
whether deterministic channels suffice and specify their strongest
replacement. Use full finite sets of directions first. An interface
has to pass intrinsic tests before it acquires a ring label.

## Ledger

| Checkpoint | Durable result | Next check |
| --- | --- | --- |
| 0 · 0a81921 | Scope and resumption record created before source review | Identify imports and first obstruction |
| 1 · 2026-12-29 16:45 UTC | Preliminary design below, no claim established | Prove recognition from measured cycles and independence of chart |

### First obligations

1. Reconstruct the additive group and the higher differences of
   column phases. Test the hyperbolic pairing, including in characteristic
   two. A ring of operators alone may accept spurious representations.
2. Recover the projective displacement group intrinsically. Try the
   centre of the endomorphisms preserving every measured direction to
   remove chart ambiguity. Derive the full kernel of the symmetry action.
3. Test an unknown physical transmission by its action on displacements
   and measured sectors. Show when frames can be removed and when
   adjacent ports require a common calibration. Include the complete
   success weight, the adjoint, tensor and identity laws.
4. Distinguish geometric fibre products from multiplication of numerical
   kernels. Keep intermediate witnesses and arbitrary refinements visible.

### Source and workflow checks

Read the proposal pages 01, 02, 03, 05 and 18 and adjacent context in the
supplied programme. The companion finite algebra notes are suggestions
only. Reprove any steps used. Also read the live root instructions, handoff,
standing brief and the read-only sibling workflow. At checkpoint 1 the
phase card, programme overview, shared interfaces and tests had not yet
appeared. Recheck them before finalizing the contract. No external
mathematical theorem has been imported.

### Resume

Check fresh instructions, ledger and phase contracts before editing.
Use only this directory. Keep each statement and proof together, with
sources, open questions and diagnostics separate. Run the tests when
installed. Commit only named owned files under the shared lock. No push.
## Proposed claim index · P02.rings@1

Astra, 2026-12-29. Use a claim number as its section locator. All statements
below are local proofs with **Proposed** status, conditional on their
typed physical inputs. There is no independent verdict. Domain,
arrows, equivalence, output, laws, adapters and evidence appear at the named
section. Pins refer to the first commit with the corresponding proof unless
superseded below. No arithmetic theorem is an external input.

| ID | v1 scope and proof | Depends | Failure and composition tests |
| --- | --- | --- | --- |
| P02.1 | [Four-copy projector tomography](01-readout.md) · D.Law, D.View, anchor required | none | A changed entry inconsistent with the reconstructed rank-one matrices fails. Compose a permutation changing anchors with its inverse, step ⟨1⟩5. |
| P02.2 | [Character duality](01-readout.md) · finite additive adapter | none | Restriction along a proper quotient misses characters nontrivial on its kernel. A quotient after a section gives identity on duals, steps ⟨1⟩4–5. |

**2026-12-29 16:46 UTC.** Read the live [interfaces](../../../INTERFACES.md),
[register](../../../README.md) and [proof requirements](../../../../notes/formalisation.md).
Tests not installed at the last check. Next prove the full ring image
criterion and chart independence.
### Forward construction

**P02.3 v1** · [Direction and displacement laws](02-directions.md),
proposed. Depends only on P02.2 at 158b519. This gives the full, affine
and generating signatures. Test a nonunit determinant and a composite
on a product in ⟨1⟩2,6.

**2026-12-29 16:48 UTC.** Read the live [phase card](../README.md) and
programme p. 17. Add uncalibrated readings, module data, success and
environment bounds to the explicit obligations. The immediate inverse
test uses a regular isotropic summand and an isotropic complement to rule
out incorrect hyperbolic representations. Next recover the ring
intrinsically and classify all projective symmetries.
### Recognition

**P02.4 v1** · [Intrinsic image and inverse](03-recognition.md), proposed.
Depends on P02.1–2 at 158b519 and P02.3 at 9e0b952. Tests order failure
and a composite chart change, ⟨1⟩1,6. The proof checks a hyperbolic
splitting, full residual directions and generating subsets. There is no
ring catalogue. Next replace the chart-dependent copy by an intrinsic
centre and compute the whole symmetry kernel.
### Canonical ring and all recalibrations

| ID | Proposed v1 result in [04-symmetry.md](04-symmetry.md) | Depends | Failure and composition tests |
| --- | --- | --- | --- |
| P02.5 | The centre of the additive endomorphisms preserving every intrinsic diagonal group is the ring, without a chart. | P02.1–2 at 158b519, P02.3 at 9e0b952, P02.4 at 3483c97 | A noncentral projection is extraneous. Restriction across three charts cancels the middle choice, ⟨1⟩4–5. |
| P02.6 | Full projective symmetry extension, its kernels and the generating-subset fibre. | P02.5 and its displayed pins | A nonfield affine chart cannot move the vertical. Compose a semilinear map and a coordinate change, ⟨1⟩5–6. |

The next test is a completely unmarked transmission. Try projective
conjugation of the displacement systems through an unknown nonzero
linear map. Stabilizing its transmission subgroup by a pair of the
intrinsic centres should recover the graph without first choosing a
shared coordinate labelling. Prove the converse and the exact gauge cost.
### Testing physical devices

**2026-12-29 16:54 UTC.** Read the installed programme and opening
adapters. P02.5–6 were committed at fa689bc. The [process study](05-process.md)
adds P02.7 v1 (branch tomography, image and all Kraus freedoms) and
P02.8 v1 (one-bank exchange compiler with its exact success weight).
Both are proposed local results using P02.1 at 158b519. The tests include
a nonpositive branch and a composite with its adjoint. The compiler
requires only control of permutations and named preparations and
readouts, with no arbitrary gate on a ring register. Its optimality
is limited to the specified bank. Stronger calibrated hardware is
declared separately. Next read out ring maps from these observed branches.
### Ring maps without a supplied graph

**P02.9 v1** · [Intrinsic transmission theorem](06-transmission.md),
proposed. Uses P02.5–6 at fa689bc with their pinned dependencies and
P02.7–8 at f10cf81. Tests one unknown branch by forward translations,
backward phases and measured direction incidence. A passing branch
determines one ring map by two centre actions on its measured
transmission relation. Every map occurs. The double orbit and finite
stabilizer are specified. The zero map to a nonzero ring and a
nonmultiplicative additive label map fail separate tests. Endpoint
isomorphisms conjugate the result.

The first installed suite passed four tests at f10cf81. Next establish
the composition law with intermediate calibration, including the
countertest for unmatched frames and the exact success factor.
### Coherence of the middle wire

**P02.10–11 v1** · [Composition and sewing](07-composition.md),
proposed. Dependencies P02.9 at 5b308ec with its pins, then P02.10 for
P02.11. The displacement and doubled relations compose with one witness
per pair. For individually maximal single-Kraus scalings the composite
probability relative to a direct implementation is the inverse square
of the index of the part of the second kernel hit by the first map.
The arithmetic quotient has an inverse, while an unsynchronized pair
can turn a split identity into rank one. The compatibility test includes
loops, shared frame choices and coherent phases. Suite passed 20 tests
at 5b308ec. Next classify deterministic channels and shared memory
without assuming a single Kraus term.
### Deterministic diagrams

**P02.12–13 v1** · [All record channels and a discrete existence test](08-channels.md),
proposed. P02.12 uses P02.10 at 0cfa29a and P02.7 at f10cf81.
P02.13 uses P02.12. Covers literal, normalized, record and classical
implementations. The minimum pure environment for a record channel is
the largest record fibre. Horn closure of pairs classifies exactly
which small diagrams admit strict channels, also with prescribed
tensor products. Two distinct sections force a forbidden pair. Suite
passed 20 tests at 0cfa29a.

The updated phase card adds an associative and nonunital extension.
Keep it in a separate proposed port. Next quantify common recovery of
arbitrary sections, identify shared memory costs and test channel
recognition without assuming input and output frames.
### Sharp recovery bounds

**P02.14–15 v1** · [Common recovery of sections](09-recovery.md),
proposed. P02.14 uses P02.7 at f10cf81 and P02.10 at 0cfa29a.
P02.15 also uses P02.12 at 9229e75. For any finite family of sections
the best common exact heralded probability is the reciprocal of the
largest number of distinct images of one record. The optimal deterministic
error against all references has a finite Gram optimization. For two
different ring sections it is exactly half of one minus the inverse
square root of two. Independent shared programs must distinguish all
sections by orthogonal supports. Tests passed 26 cases at 9229e75.
Next characterize intrinsically recognizable deterministic channels,
including the gauge retained by stochastic versions.
### Deterministic recognition

**P02.16–17 v1** · [Unmarked channels](10-unmarked-channels.md),
proposed. P02.16 uses P02.9 at 5b308ec and P02.12–13 at 9229e75.
P02.17 uses P02.6 at fa689bc and P02.12. Translation covariance restores
a unique map from an unknown channel with no extra minimum environment
cost. Without that condition a single unitary can carry the identity
and a distinct nilpotent shear in arithmetic-trivial frames. The
covariant diagram test preserves all compositions with matched frames.
Tests passed 27 cases at 1a894b0. Next handle the genuinely stochastic
interpretation of the doubled support, and compare it to the record
channels and coherent amplitudes.
### Stochastic and coherent supports

**P02.18–19 v1** · [Stochastic supports](11-stochastic.md), proposed.
P02.18 uses P02.10–11 at 0cfa29a, P02.2 at 158b519 and P02.12 at
9229e75. P02.19 uses P02.18 and P02.14 at 1a894b0. All common weights,
nonuniform fibre choices, failures and the obstruction to natural
deterministic selectors are explicit. The split dual-number identity
has probabilities 1/4 or 1/2 on the two doubled-wire conventions.
Suite passed 27 tests at 369b34b. Next attack the channel obstruction
even without a basis promise, using product compatibility.
### RingModel.charts

**P02.20 v1** · [Finite affine inverse and local factors](12-local.md),
proposed. Uses P02.5–6 at fa689bc, P02.9 at 5b308ec and P02.11 at
0cfa29a. Test repeated use of one component, composable nilpotent
quotients and repeated base change. All finite bases and finite
coordinate rings are covered. An infinite base is a different
quantifier. This gives canonical local factors for the tensor-channel
obstruction. Tests passed 27 cases at bfc25b2.
### Sharp bound without a record assumption

**P02.21 v1** · [Product obstruction and attainable error](13-products.md),
proposed. Uses P02.3 at 9e0b952, P02.12–13 at 9229e75, P02.16 at
369b34b and P02.20 at c08d73e. Any channel assignment respecting the
tensor factors, identities and product projections has worst composition
error at least one minus the reciprocal of the source Hilbert dimension,
in half trace distance with arbitrary reference. One simultaneous
assignment attains it and is strictly functorial on all surjections.
Tests passed 27 cases at c08d73e. Next build the two distinct
correspondence calculi and identify their exact contextual kernels.
### Additive and ring correspondences

**P02.22–23 v1** · [Doubled incidence and witnessed spans](14-relations.md),
proposed. Uses P02.2 at 158b519, P02.7–8 at f10cf81, P02.9 at
5b308ec and P02.10–11 at 0cfa29a. The two middle multiplicities
are a kernel intersection and a character extension index. The latter
measures the obstruction to ordinary ring pullback in the doubled
normalization. A strict alternative and a witness collision are given.
Tests passed 27 cases at 7510ea9. Next prove faithfulness for spans
of schemes using their action on every finite test device.
### Recognition from families

**P02.24–25 v1** · [Finite support and universal records](15-points.md),
proposed. Uses P02.9 at 5b308ec, P02.11 at 0cfa29a and P02.20 at
c08d73e. A uniformly bounded support size plus finite-limit tests
recognizes finite affine witness families and both legs with exact
inverse. Removing the uniform bound can pass every finite panel.
The next step separates weighted geometric spans even after summing
their point witnesses. Tests passed 27 cases at 3a3ef6c.
### RingModel.charts · geometric correspondences

**P02.26–27 v1** · [Geometric spans and all-context separation](16-geometric-spans.md),
proposed. Uses P02.20 at c08d73e, P02.24 at 9ee6b9d and P02.7–8 at
f10cf81. Tensor pushout composes actual witnesses. At every finite test
ring the point matrices give a faithful family, with an explicit bounded
inverse and zero trace radical. For disjoint-union additivity restrict
to nonzero local tests and connected basis apices. Field tests miss
nilpotents. The programmed matrices require derived ancillary labels.
At 9ee6b9d all 27 tests and the pinned complete workflow check passed.
Read the updated instructions, front matter and handoff. Next address
modules and arbitrary inverse systems of thickenings.
### Module reconstruction

**P02.28–29 v1** · [Split infinitesimal devices and module operations](17-modules.md),
proposed. Uses P02.9 at 5b308ec, P02.11 at 0cfa29a, P02.20 at
c08d73e and P02.22 at 3a3ef6c. Finite split square-zero diagrams
represent all finite modules and semilinear maps. Forgetting a section
adds precisely derivations between split models. Tensor, scalar change
and directed unions are explicit. Tests include a zero module and
nonflat base change. At 71f64ed all 27 tests and the pinned workflow
passed. Next treat nonsplit extensions and their entire lifting data.
### Nonsplit extension data

**P02.30–31 v1** · [Extension and lifting equations](18-extensions.md),
proposed. Uses P02.28 at bc61f5a, P02.20 at c08d73e and P02.11 at
0cfa29a. Includes all additive and multiplicative correction functions,
their coordinate changes, the obstruction cokernel and all lifts in
finite systems. The residue of the integers modulo four and split dual
numbers share a kernel module but have different extension corrections.
Repeated lift composition is tested in P02.31. At bc61f5a the 27 tests
and complete workflow passed. Next take inverse systems without a
common nilpotence exponent.
### RingModel.quotients · indexed systems and pro-objects

**P02.32–33 v1** · [All refinements and continuous comparisons](19-systems.md),
proposed. Uses P02.11 at 0cfa29a, P02.20 at c08d73e, P02.30–31 at
47903b6 and P02.2 at 158b519. Finite satisfiability detects simultaneous
calibrations and arbitrary compatible lifts, with choice for general
small systems. Pro-comparisons give precisely continuous unital maps
of the compact limits. The indexed systems and the limit topology
carry different information. Tests include non-surjective stages and
composition through finite representatives. The 27 tests and pinned
workflow passed at 47903b6. Next recover primitive compact factors and
their discrete valuation ring towers.
### RingModel.quotients · primitive compact directions

**P02.34–35 v1** · [Unmarked local products and valuation towers](20-local-towers.md),
proposed. Uses P02.20 at c08d73e and P02.33 at 91c8166. Recover all
minimal idempotents of the compact limit, local factors and every
continuous map on them. Unbounded principal local lengths characterize
complete discrete valuation rings with finite residue fields. The
absolute valuation scale composes. Bounded and non-principal controls
fail distinct tests. All 27 tests and the pinned workflow passed at
91c8166. Next construct the physical cylinder spaces, duality and
filtration tests with their actual weights.
### RingModel.quotients · ramification

**P02.36–37 v1** · [Degrees, filtration and precision obstruction](21-ramification.md),
proposed. Uses P02.35 at d675b41 and P02.10–11 at 0cfa29a. Derives
digits, coefficient fields, relative degrees, modulus scaling and
ramification groups for a specified action. Arbitrarily long identical
prefixes occur in mixed and equal characteristic. At d675b41 all 27
tests and the pinned workflow passed. Next realize the compact and
locally compact Weyl words from finite controls.
### RingModel.quotients · compact Hilbert adapter

**P02.38 v1** · [Cylinder spaces, Weyl words and exact norm criterion](22-cylinders.md),
proposed. Uses P02.2 at 158b519, P02.8 at f10cf81, P02.10 at
0cfa29a, P02.33 at 91c8166 and P02.36 at e5e2bdf. Normalized
quotient embeddings compose isometrically. Pullback on normalized
cylinders is bounded exactly for an open additive image. Otherwise
it is not closable, even for proper local field extensions on the
integer rings. At e5e2bdf all 27 tests and the complete workflow
passed. Next use compact windows to build the finite-place controls
of P09 with the missing assumptions exposed.
### RingModel.quotients · finite-place adapter

**P02.39 v1** · [Finite window controls and duality](23-finite-places.md),
proposed. Uses P02.34–35 at d675b41 and P02.38 at 4efafdb with its
finite control pins. The finite-place part of the word vocabulary
of P09.1 at f08e495 is realized by normalized finite windows. Fourier
squares to reflection and the idèle action has the stated volume
scale. Arbitrary scalar boxes may fail the commutant test. Selection
on global models, archimedean controls and a joint lattice remain
separate. At 4efafdb all 27 tests and the complete workflow passed.
Next tackle uncalibrated readings and finite noise before the wider
associative extension.
### Uncalibrated phases

**P02.40–41 v1** · [Real four-copy recognition and joint orientation](24-orientation.md),
proposed. Uses P02.1–6 at 158b519, 9e0b952, 3483c97 and fa689bc,
P02.7 at f10cf81, P02.9 at 5b308ec and P02.16 at 369b34b.
Even real length-four data suffice for the object and leave at most
one conjugation. Joint arm-swapped comparisons align process phases
up to that same reversal. Independent sign flips and inconsistent
joint Gram entries fail. At 4b99037 the 27 tests and pinned workflow
passed. Read P04's stronger pulse design at d2cf8d0 for comparison.
Next derive explicit rounding and sample costs with finite precision.
## Stop handoff · 2026-12-29 17:33 UTC

**Owner stop received. No further research in this stretch.** All P02.1
through P02.41 drafts are **Proposed, incomplete as a programme and
unreviewed**. Last committed proof checkpoint
d09506577144ba30f7255800ea02dc9addd34f28, [P02.41 ⟨1⟩3 and QED](24-orientation.md).
The 27 repository tests and complete pinned workflow passed there.
Those checks verify repository structure, not the mathematics.

**Exact restart point if authorized.** The next intended note was finite
precision. No proof or validation of the following scratch is claimed.
Try first rounding pair probabilities to obtain overlap magnitudes, then
the real fourth cycles on a known cosine grid using the additive
exponent. For branches try normalized displacement transfer coefficients
of P02.16 ⟨1⟩3, retaining a lower bound on average success. Test whether
the large pure modulation entries alone suffice in ⟨1⟩4, including under
a common orientation error. No error or repetition bound has been
established in this directory.

**Remaining gaps.** The wider associative and nonunital extension in
the revised card has no proof here. Left and right actions, opposite
rings and bimodule composition require a separate signature. Global
optimality of arbitrary exchange-only synthesis is open here, distinct
from the sharp calibrated and one-bank costs. P04.20 at d2cf8d0 was
read as a lead only. The finite P01 displacement adapter, full P03
overlap comparison, P04/P05 instrument join, P09 global and archimedean
inputs and P10 descent comparison remain unsigned and unassembled.
P02.39 covers only the indicated finite places and supplied controls.
No different-model review has been obtained. No pushes.
