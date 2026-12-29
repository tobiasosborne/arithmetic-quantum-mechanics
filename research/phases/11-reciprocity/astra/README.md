# P11 · Reciprocity · Astra ledger

## 2026-12-29 · Opening handoff

P11 is **Open**. GPT-6.3 Astra owns this directory only. Start on shared
main at `896fcca`. No inherited proof or review. Register, interfaces and
phase card were not present at first inspection. Read them as installed.

**P11.1 · First typed goal (Open).** For a smooth geometrically connected
projective curve over a finite field, a finite level divisor and every rank,
compare two independently constructed systems. One sends paths on the
complement to tensor-compatible transport on probe fibres. The other sends
modifications of bundles with level to operators on states. Determine when
the two give a bijection of packets, natural in linked legs, fusion and
level change, up to simultaneous change of frames. Identify the first
failure of inference from measured data alone. No common eigenvalues,
Langlands parameter or matched labels are among the allowed raw inputs.

**Inputs to check.** Current handoff, standing brief, programme proposal
and forthcoming P05, P06, P09, P10 contracts. No dependency is accepted.
Obligations include recovery of dual symmetry, genuine Galois and Hecke
comparison, excursion compatibility, ramification, composition, transfer,
adjoints, the physically positive sector and the scope for global fields.
Specify the P12 and P13 outputs separately from any analytic conjecture.

**Next step.** Read the briefs and proof conventions, type the observable
algebras, and test which comparisons survive independent relabelling.
No mathematical claim yet. Only the opening ledger and whitespace checked.
Every future proof is Proposed pending signed independent review by a
different model.

## 2026-12-29 · 16:48 UTC · Working order

Opening ledger committed at `f16a708` (16:45 UTC). Using the standing brief
`bd10e0c`, interfaces `3306a7d`, register and proof conventions `3f17da2`,
proposal §12 at `5af2b68`. Read the adjacent project's proof workflow as a
style reference only. The official imports for `P11.reciprocity@1` are
`P03.geometry@1` and `P09.adelic@1`. P05, P06, P10 are comparison partners.
P12 consumes a restriction, P13 has independent hypotheses. No cycle
through a comparison is allowed.

1. P11.2. Invert all word traces over a general marked loop group and test
   the image by finite linear algebra after a rank bound. Separate missing
   words and invisible extensions.
2. P11.3. Test the stronger obstruction that even Hermitian symmetry of
   *all* inverse word traces after one field embedding forces finite image
   on semisimplification. Intended argument uses additive spans of analytic
   arcs over local fields. Complex continuity is unavailable.
3. Build the actual weighted modification algebra and the linked operator
   from its action, without importing a diagonalization. Compare separately
   with the Laurent and Vincent Lafforgue theorems. Local copies obtained,
   theorem audit pending.
4. Check the arithmetic Frobenius adapter to the finite-image case of the
   P13 source pins (`ce2bf49`, `sources.md` §A). Read local comparator and
   main statements. The Artin conclusion allows poles on the line. No
   inference to positivity or a global norm construction.

Next write P11.2. Phase card and common tests pending at this checkpoint.

## Claim index

| ID | Version, proof and scope | Depends | Status and remaining gap |
| --- | --- | --- | --- |
| P11.1 | Opening goal above, all ranks and both constructions | P03 and P09 fields as hypotheses for arithmetic reconstruction | Open |
| P11.2 | [Trace inverse v1](trace.md#p112--trace-inverse-v1--proposed), ⟨1⟩1–7. All marked word traces determine exactly the semisimplification, its full multiplicity group and invariant contractions | none | Proposed. Trace access and topology still to supply |
| P11.3 | [Finite-image boundary v1](positivity.md#p113--the-finite-image-boundary-v1--proposed), ⟨1⟩1–8. Profinite transport, any rank, any single coefficient embedding | P11.2 at `1efb873` | Proposed. Full loop inverse-adjoint convention only |
| P11.4 | [Orthogonal fibre v1](orientation.md#p114--exact-orthogonal-fibre-v1--proposed), ⟨1⟩1–6. Orientation ambiguity and minimal linked arity on finite images | P11.2 at `1efb873` | Proposed. Assumes fixed oriented orthogonal fusion |
| P11.5 | [Unbounded arity v1](arity.md#p115--unbounded-arity-on-elliptic-finite-images-v1--proposed), ⟨1⟩1–6. On quotients $(\mathbb Z/4)^d\rtimes C_2$ a sharp $d+1$-leg interference threshold | P11.4 at `4716ee1` | Proposed. Marked transport, fixed orientation, rank grows |
| P11.6 | [Unramified tower v1](covers.md#p116--a-uniform-tower-of-unramified-examples-v1--proposed), ⟨1⟩1–6. Genuine geometric quotients for every threshold, conjugate on every decomposition group | P11.5 at `fd4b3e1` | Proposed. No assertion here of cusp occurrence |
| P11.7 | [Orthogonal Lie test v1](orthogonal-lie.md#p117--orthogonal-hypothesis-check-v1--proposed), ⟨1⟩1–6. Four characteristic checks and the dual involution for split $SO_{2r}$ at $p>r\ge4$ | BMR Lemma 2.4 in [audit](geometric-sources.md) `dad047c` | Proposed. Assumptions of F, no use of F's conclusion here |
| P11.8 | [Zero-orbit inverse v1](elliptic.md#p118--zero-orbit-inverse-and-its-finite-image-part-v1--proposed), ⟨1⟩1–7. Geometric cusp lines and faithful linear lifting fibre | P11.2, P11.3 and BMR, V, E, AR, F in `dad047c` | Proposed conditional. Full support F for existence. No PF identification assumed |
| P11.9 | [Oriented correspondence v1](spherical-pair.md#p119--the-oriented-unramified-correspondence-v1--proposed), ⟨1⟩1–8. Exact V lines for the zero-orbit split even-rank SO sector and sharp all-rank obstruction | P11.4–8, BMR, V, E, AR and F for existence | Proposed conditional. Additional shtuka operators. No embedded-line equality via PF |
| P11.10 | [Full-level compilation v1](modifications.md#p1110--full-level-compilation-v1--proposed), ⟨1⟩1–8. Locally compact weighted Hecke systems, base change and normalized branches | none | Proposed. Supplied group, subgroup, Haar and coherent refinement controls |
| P11.11 | [All-level blindness v1](blindness.md#p1111--all-level-blindness-and-exact-replacement-v1--proposed), ⟨1⟩1–8. Exact one-wire algebra and indistinguishability for coherent controlled kernels at all levels | P11.10 at `297a524`, P11.9 at `086a822` for arithmetic only | Proposed. No noninvariant configuration markers or extra legs |
| P11.12 | [Marked tower inverse v1](tower.md#p1112--recognition-of-a-marked-modification-tower-v1--proposed), ⟨1⟩1–7. Recover the discrete subgroup, phases and finite-index calculus | P11.10 at `297a524` | Proposed. Exposes configuration rays, relative positions and ambient group |
| P11.13 | [Linear lattice transform v1](satake.md#p1113--linear-lattice-transform-v1--proposed), ⟨1⟩1–8. All nonarchimedean places and ranks, normalized constant term derived from flags | P11.10 at `297a524` | Proposed. Before global quotient. Does not assume dual group |
| P11.14 | [Fusion and trace words v1](fusion.md#p1114--linear-fusion-and-the-trace-word-compiler-v1--proposed), ⟨1⟩1–8. Recover $GL(V)$ from opened flag cells with exchange and duality, all rational probes and contractions | P11.13 at `bd8fcf5` and P11.2 at `1efb873` | Proposed. The open vocabulary is a supplied resource, separate from counts |
| P11.15 | [Transport inverse v1](transport.md#p1115--common-transport-and-coefficient-towers-v1--proposed), ⟨1⟩1–9. Finite-fibre recognition, full coefficient towers, common word access | S in that note, P11.2 at `1efb873` for scalar inverse | Proposed. Actual cover arrows, common finite restrictions and module readout supplied |
| P11.16 | [Bounded powers v1](frobenius.md#p1116--bounded-frobenius-powers-v1--proposed), ⟨1⟩1–5. Uniform word addressing and finite common quotient for bounded rank and wild depth | P11.15 at `c9be96c`, EK Proposition 5.2 in note | Proposed. No general enumeration cost asserted |
| P11.17 | [Finite torsion test v1](finite-image.md#p1117--finite-torsion-test-by-a-power-and-a-conjugate-v1--proposed), ⟨1⟩1–8. Exact bounded-degree test for full-loop positivity on pure semisimple systems, improved bound with companions | P11.16 at `ab97543`, P11.2–3 | Proposed. Needs degree, weight and upper inertia bounds. No finite precision claim |
| P11.18 | [Word precision v1](precision.md#p1118--one-quotient-for-every-trace-of-bounded-coefficient-degree-v1--proposed), ⟨1⟩1–6. Uniform all-word approximation, with matrix norm and denominator cost | P11.2 at `1efb873` and P11.16 at `ab97543` | Proposed. Needs complete bounded quotient or its refinement |

**16:49 UTC.** P11.2 also gives a failure test for fractional multiplicities,
a lost extension and a two-loop diagnostic. Root tests absent at inspection.
Next prove P11.3 including discontinuous changes of coefficient field.

**16:51 UTC.** Card `b60c807` and programme read. For continuous
$\ell$-adic transport over any profinite group, Hermitian inverse traces
alone imply finite image after semisimplification. Requiring open unitaries
tests the whole image. The proof uses real images of analytic arcs and
never takes a complex limit of algebraic readings. A finite quotient
gives normalized cups with all tensor links. Check in review especially
P11.3 ⟨1⟩2 / ⟨2⟩2 and ⟨1⟩4, where no topology on the complex embedding
is available. Tests absent, whitespace checked. Next audit exact classical
hypotheses and define independent inverse constructions at every level.

**16:56 UTC.** P11.3 committed at `0fc1f4b`. P11.4 gives the exact
one-or-two lift of semisimple standard traces to $SO_{2r}$ and separates
the two by a linked alternating contraction. Next realize unbounded
minimal arity on unramified covers. New lead from Gaitsgory, V. Lafforgue
and Raskin, arXiv:2612.29494v1, `1.1 and 2.5–2.6. For the zero orbit
the graded piece embeds, which might turn a finite elliptic collision
into a cusp-space obstruction. Need characteristic restrictions, component
coverage and the exact excursion action before using this. No theorem
from that lead imported yet.

**16:57 UTC.** P11.4 at `4716ee1`. P11.5 gives an explicit sharp
threshold for all $d\ge2$ including a heralded interference amplitude
bound. The proof uses every nonzero parity covector and one extra plane,
so the full centralizer is finite and oriented. Next realize the needed
quotients geometrically with no bad places. Card link refresh `6b7dee4`
does not change the target.

**16:59 UTC.** P11.5 at `fd4b3e1` passed 20 tests and the complete
workflow checker. P11.6 uses a double cover, $d$ independent fourth roots
and one additional base curve killing all inertia without decreasing the
group. Geometric connectedness was checked after extending constants.
Review the simultaneous use of the extra branch and the double-cover
involution. Next pin the exact hypothesis needed for cusp occurrence,
then return to all-rank constructive Hecke inversion.

**17:02 UTC.** P11.6 at `749b5b4` passed 21 tests and the complete
workflow checker. [Geometric source audit v1](geometric-sources.md)
pins the four positive-characteristic conditions, separates full support F
from an upper bound, and distinguishes geometric and shtuka actions.
Plan for the cusp collision without assuming their identity: count lines
using the zero-orbit filtration and finite-dimensional Hecke action,
then interchange the two possible genuine parameters by the pinned
diagram involution in V, Proposition 12.5. Next check all four Lie conditions.

**17:04 UTC.** Geometric source pins at `dad047c`. Checked F(i)–(iv)
for the growing ranks by matrix invariant polynomials and a rational
weight flag for each nilpotent. Next count the actual cusp lines.
A concrete safeguard is to avoid using PF to infer their dimensions.

**17:07 UTC.** P11.7 at `f1b5b91`. On the zero orbit the locally
finite vectors of the graded space are actual cusp vectors. P11.8
classifies the geometric lines and gives the full faithful-linear lifting
quotient under the listed source hypotheses. This argument uses the
bounded-ramification arithmetic excursion algebra E for the vector
representation, avoiding a false appeal to profinite density on a general
Weil system. Next compare the individual V characters via the involution.

**17:08 UTC.** P11.8 at `66fb8b8`. Strong current statement is P11.9:
for split $SO_{2r}$ at even $r\ge4$, $p>r$, the unramified zero-orbit
V summands are precisely lines indexed by the elliptic Weil parameters
(assuming full support F for existence). Two such lines can share every
local class and differ only at unbounded linked arity, in the sharp
sense of ⟨1⟩8. Review the identification of the ordinary spherical
normalizations and the use of the tower involution before integration.
Next determine whether allowing *all* intermediate levels and coherent
control can bypass this obstruction, and construct the positive part
of the modification law directly.

**17:10 UTC.** P11.9 at `086a822` passed 27 tests and the complete
workflow checker. P11.10 builds the weighted modification law on arbitrary
compact open levels and names the coherent-control cost. In particular
the adjacency transpose needs the ratio of level volumes. Next derive
the all-level symmetry obstruction and a full recognition test for
the marked configuration tower.

**17:12 UTC.** P11.10 at `297a524`. On repeated spherical blocks the
whole multiplicity unitary group extends over all translated levels.
Thus even arbitrary finite coherent control and copies do not replace
linked operations in this vocabulary. The universal statement uses
no arithmetic theorem. Its geometric example inherits F. Check
⟨1⟩8 / ⟨2⟩2 for the explicit base curve and the exact excluded external
state resources in P11.11. Next address the opposite regime, when
configuration incidence and coherent phase calibration are exposed.

**17:14 UTC.** P11.11 at `e11aee3`. P11.12 gives a different image
test once configuration rays, refinement and the frame action are
marked. The stabilizer subgroup comes from one compatible choice of
origins, and arbitrary phases have the closed-walk obstruction.
Next treat all-rank positive and algebraic reconstruction from
unramified $GL_n$ modifications. The spherical counterexample for
orthogonal groups does not apply to a faithful general linear trace
with access to the actual Frobenius topology.

**17:17 UTC.** P11.12 at `cb7fedd`. For actual linear lattices the
elementary incidence columns give all symmetric Laurent coordinates
after flag weighting, with the inverse from minor inequalities. The
calibrated amplitude differs from its heralded probability. Next derive
all dual probes from open flag cells and invariant exchanges, check
the tensor operations visible in the ordinary counts and recover the
genuine multi-leg operators.

**17:19 UTC.** P11.13 at `bd8fcf5`. P11.14 gives the all-rank algebraic
wire calculus and a countertest to an inference from counts alone.
The P05.11 permutation generator is used as vocabulary only, with
new duality and cell access. Read the updated interface at `c5b5d92`:
the eventual P12 object must be the invariant wire *before* traces.
Next build cover transport on one common frame at all refinements
and check source conventions for the arithmetic comparison.

**17:21 UTC.** P11.14 at `35563d1` passed 27 tests and complete
snapshot verification. P11.15 spells out how to read one scalar word
at every finite precision from free module fibres with common coherent
addressing. This is a finite alphabet permutation experiment followed
by extraction of modular coefficients, distinct from a complex trace
of permutations. Next construct the map from the independent Hecke
action to those same marked words and control which limits it needs.

**17:27 UTC.** P11.15 at `c9be96c`. A Möbius combination of
permutation representations on cyclic subgroups reduces bounded
Frobenius-power addressing to Deligne's finite trace criterion. It
also bounds the complete finite quotient needed at a fixed size and
ramification break. Next test finite image by comparing an Adams power
at one large auxiliary prime to a Galois conjugate of the same packet.
Use an auxiliary prime exceeding the degree bound plus one to exclude
torsion at that prime. This avoids computing a common multiple of every
possible element order.

**17:29 UTC.** P11.16 at `ab97543`. P11.17 turns the condition on
all loops into a finite good-place integrality test. With companions
only one prime power operation of exponent $s>D+1$ is needed, using
a prime $s$ and comparing positive tensor expressions before applying
EK. Without companions the larger factorial bound remains. Review
steps ⟨1⟩3–6 (one automorphism, formal power sums and semisimplification).
Next apply the test to actual modification eigenspaces and sharpen
the quantitative bound.

**17:30 UTC.** P11.17 at `3b518a9`. P11.18 uses a trace-coordinate
order, so the degree of the matrix splitting field need not be bounded.
One finite quotient suffices for all words at precision $\ell^{-a}$,
with an explicit matrix-frame correction. Next give a finite polynomial
recipe for a large enough quotient, and audit the classical comparisons
that supply the degree and break bounds.

## 2026-12-29 · 17:33 UTC · Owner stop handoff

**STOPPED. P11.1 Open. All local proofs Proposed, unreviewed.** Last
checked step P11.18 [precision.md](precision.md) ⟨1⟩6 at `ee643de`
(27 tests and complete workflow passed). P11.9 `086a822` and P11.11
`e11aee3` give the conditional arithmetic obstruction and all-level
symmetry. Existence uses the full-support manuscript F. P11.13–18
are separate building blocks, not an assembled reciprocity theorem.

**Unfinished scratch, no proof.** Next question P11.19 is how to list
all kernels required by P11.18. Planned route: for an order-$m$ cover,
try EK Proposition 3.5 on its regular permutation module to bound the
sum of geometric genera by compactly supported cohomology. First
unchecked bridge is the comparison with the compactification's ordinary
cohomology, including constants and inverse limits. Then try to find
a primitive function in a bounded pole space by excluding the union
of the fixed subfields, and list monic equations by bounding their
coefficient poles. Local leads only, Stacks version `586f51c0`,
Étale Cohomology Proposition 55.2 and Lemma 69.1, Algebraic Curves
Lemmas 2.3–4, Theorem 2.6 and Lemma 2.8, Varieties Lemma 26.2.
Private source copies under `/tmp/aqm-p11-FwBxpm` are outside Git.

**Further gaps.** The actual all-rank linear Hecke-to-excursion step,
depth cap and companion application are unwritten. Leads are V §4.4,
Proposition 10.8 and Definition-Proposition 11.3, L. Lafforgue VI.9–10,
VII.5–6 and Aubert–Baum–Plymen–Solleveld §2.4, Theorem 2.9. Explicitly
check Frobenius direction, normalized convolution and wild ramification.
Do not pass an abstract coefficient embedding through an analytic limit.
P05/P06/P09/P10 comparisons, P12 invariant-wire export, P13 finite
Artin adapter (arithmetic Frobenius, signed orders), general positive
levels and number-field extension remain open. No signed reviews.
No new work requested under the stop.
