# P09 · Adelic reconstruction

## 2026-12-29 · Opening ledger

Assigned to GPT-6.3 Astra in `research/phases/09-adelic/astra/` only.
Target P09 is **Open**. Proof drafts will be **Proposed** pending signed
independent review by a different model. Checkout inspected at `ce2bf49`.

**P09.1 · First typed goal (Open).** Given a comparison system with
observable additive translations, multiplicative operations and a topology
(to be matched to P01 and P02), recover the local factors and their
valuation data functorially on comparison isomorphisms. No place labels
or diagonal field may enter the reconstruction. First determine which
operational data suffice even to recover a topological ring.

**Inputs available.** The assignment, root instructions, current handoff,
standing brief and proposal are on disk. The claim register, interface
document and phase card were absent on first inspection. No upstream
theorem or archived claim is assumed.

**Outstanding.** Identify joint laws forcing a discrete cocompact subgroup,
its multipliers and the actual global embeddings. Distinguish locally
equivalent fields. Prove convergence and regularisation for physical
preparations, Fourier and Poisson compatibility, and type the outputs for
P10, P11 and P12. State obstructions and exact replacements where needed.

**Next step.** Read the standing brief, proposal sections 01, 02, 10–13
and live workflow, then specify the first observable input and its gauges.
No proof or test run yet. Recheck the register, contracts and card as
they arrive.

## 2026-12-29 · 16:47 UTC · Working interface

Opening ledger committed at `896fcca` (16:45 UTC). Read the current
register and Lamport guide at `3f17da2`, the standing brief, the read-only
sibling workflow, proposal 01, 02, 03, 05, 10–14 at `5af2b68` and
the interface graph at `3306a7d`. The graph gives
`P09.adelic@1 : JointLaw -> GlobalField` with the conditional import
`P02.rings@1`. P01 supplies vocabulary for the later space join.
P01's central commutator idea (draft `2b56823`, interface, local inverse)
suggests testing operator differences rather than accepting a table.

**Planned claims.** All Open until proofs are linked. The candidate input
has oriented, topological displacement roles, their central comparison
amplitudes, local refinements, a multiplication-sensitive interaction,
and a separate positive limiting law on globally available displacements.
There is no named place, pole, diagonal field or lattice among its ports.
Recover an unlabelled topological ring, a field embedded in it, local
restrictions and a self-duality with its measure conventions. Classify
calibrations and directed comparisons separately.

| ID | Question and first missing implication | Depends |
| --- | --- | --- |
| P09.1 | Can a fixed family of operational interactions recover the locally compact ring and its local towers? Need intrinsic ring and topology tests. | candidate P02 finite quotient adapter |
| P09.2 | Does extremality plus ordered moment factorisation force mutually annihilating response groups? Need to prove extremality in the full positive cone matters. | none |
| P09.3 | Do two isolation gaps force a lattice? Can irreducibility of observable dilation symmetry on translations force a field of multipliers? | P09.2, topological duality to justify |
| P09.4 | Is the reconstructed field global, are all its places present exactly once and is the scale an idèle? Try the prime or rational-function subfield, dimension bounds and local spanning. | P09.1, P09.3 |

**Obligations beyond these claims.** Normalised preparations and the
distributional comb have different limits. Prove convergence and costs
for each allowed reading, including Poisson, and determine what finite
contexts lose. Compare arrows and families with the consumers. No
external step, numerical evidence, signed review or test suite yet.
The phase card and programme overview remain to be checked as installed.
Next prove P09.2 on the algebraic Weyl words before imposing any topology.

## 2026-12-29 · 16:50 UTC · The joint word test

Read the P09 card at `391a6a8`, proposal 18 and P10's requested scope.
This implements the first cross-place test of P09.adelic@1. The proof
uses no named place, additive subgroup or global scalar.

| ID | Status and scope | Depends | Proof and boundary |
| --- | --- | --- | --- |
| P09.2 v1 | Proposed. Extreme normalised positive Weyl readings with ordered factorisation, equivalently extremality with cross-orthogonal joint support projections, are exactly character laws on mutual annihilators. | none | [Response criterion and comparisons](axes.md#proof-of-the-response-criterion). Global exact tests, no topology or preparation yet. |
| P09.5 v1 | Proposed. Separate axial nonzero sets cannot replace the projections of jointly nonzero words even with extremality. | P09.2 same text, steps 1–2 | [Failure of the weaker test](axes.md#p095--why-the-two-axes-alone-fail). No assertion about additional joint probes. |

**Repair and next decision.** The first attempted argument silently
replaced the projection of the joint support by the axial support.
P09.5 exhibits the missing off-axis term. P09.2 uses the projection
explicitly. Next test how little dilation symmetry forces the multiplier
field. Need a topological lattice criterion, arithmetic reconstruction
and the actual physical limit. Neither the formal comb nor an extreme
discontinuous reading is a normalised vector. Programme overview and
test suite were still being installed at this point.

## 2026-12-29 · 16:54 UTC · Stronger route to test

Joint law proof at `0c87d9c`. Read the programme at `9039a7b` and
the P11 and P12 cards. No RH or other analytic theorem is required for the
inverse. Four repository unit tests and the contract declarations passed.
A search turned up an assertion about **semisimple** locally compact rings
with a discrete cocompact subfield. No source used as proof. Seek a direct
argument that also proves semisimplicity, and that the scale is invertible.

**Open proof plan, no results claimed here.** Start with a Hausdorff
second-countable locally compact commutative ring with unit, perfect
balanced comparison, a real-vector times profinite open additive chart and
no proper open ideal. All are tests on reconstructed controls. Do not
assume local factors, reducedness, a field or an invertible response label.

1. P09.3. Extend characters of a discrete subgroup using the real chart
   and a discrete quotient. Two isolated peaks should force cocompactness.
   The dilation group preserving the modulus of the joint reading should
   generate the field exactly when its action on the translation peaks
   has no proper nonzero invariant subgroup. First missing step is to
   exclude a nonzero annihilating ideal.
2. P09.6. Split off the real direction. The stabiliser of a compact
   open additive subgroup in the remainder should be a compact open
   unital ring, using absence of open proper ideals. Decompose its finite
   quotients through primitive idempotents. Recover the restricted product
   by the open ideal of denominators of each control.
3. P09.7. On each profinite local piece, choose a finite relation
   $1=\sum a_i c_i$ with $c_i$ in its maximal ideal. Try to prove that
   the ideal $I=(c_i)$ is open, its powers are cofinal and the compact
   ring is Noetherian by the associated graded ring. In characteristic
   $p$, for a finite constant field $E$ compare the leading terms of
   $\dim_{\mathbb F_p}(EU/I^n EU)$ and the corresponding function of
   $U$. Finite-index changes should preserve the leading coefficient.
   Its factorial multiple should bound every constant degree.
4. P09.8. For a transcendental scalar $t$ use the ideals of elements
   bounded in the compact ring under all positive or all negative powers.
   Stabilisation of successive intersection indices should make their sum
   open. On the finitely generated ideals split the contracting and
   invertible bounded actions by eventual idempotents modulo $I^n$.
   Orthogonal pieces should carry local scalar fields at the poles,
   zeros and residue polynomials of $t$. Group pieces over each place of
   the rational base. In characteristic zero try $p$ directly.
5. P09.4. Use the modulus of global scalar actions and the degree
   of discrete subspaces over the rational base to get equality of
   dimensions. A basis of the lattice should then identify the *whole*
   additive space and the integral tails, making the response scale a
   unit and the ring the full scalar extension. Recover completions,
   including inseparability checks, before downstream use.

Next prove the two implications in item 1. In parallel in the logical
sense only, the operational recognition, full arrow category and
regularisation questions remain open.

## 2026-12-29 · 16:56 UTC · Two peak gaps and dilation symmetry

**P09.3 v1 · Proposed.** [Lattice test](lattice.md#proof-of-the-lattice-test)
and [multiplier test](lattice.md#proof-of-the-multiplier-test).
Depends on P09.2 at `0c87d9c`, response criterion and comparisons.
For the chart and perfect balanced pairing in that note, the two
isolation gaps produce discrete cocompact response groups. With no
proper open ideal, the translation group is a line over its discrete
multiplier field exactly when the observed dilations act irreducibly.
The scale is a non-zero-divisor. The last implication proved is
faithfulness and discreteness. It remains to derive that this scale is
a unit, prove globality and supply the operative ring and pairing tests.
No classification theorem used. Next work on P09.6, the split into a
real part and compact open rings. Test the open-ideal exclusion against
a square-zero compact extension.

## 2026-12-29 · 16:58 UTC · Intrinsic restricted product

**P09.6 v1 · Proposed.** [Finite directions](blocks.md#statement).
Uses the chart and open-ideal tests defined in P09.3 at `676f43f`,
no theorem input. From the topological ring it recovers the real algebra
and the complementary restricted product, using only the stabiliser of a
compact open subgroup and primitive idempotents of its refinements.
There is no assumed local product. A preliminary block can still contain
several places. The comparison for changing the compact open subgroup is
given on the assembled product. P09.3 at `676f43f` passed the 20 tests
available at that revision. Next control a compact local ring and its
constant fields, then split the action of a rational parameter.

## 2026-12-29 · 16:59 UTC · Bounded constants

**P09.7 v1 · Proposed.** [Counting and generation](constants.md#counting-lemma)
and [constant bound](constants.md#constant-bound). The local proof
uses only a compact open profinite local ring in a nonzero ambient ring
of prime characteristic with no proper open ideal. Its application uses
P09.2 `0c87d9c`, P09.3 `676f43f` and P09.6 `f687705`.
Finite subfield degrees divide a common positive integer obtained from
the leading index polynomial. Thus the infinite recovered field has a
transcendental element. The proof also gives finite generation of all
ideals of each compact local block. The number of initial resolutions
needed to determine that polynomial is not bounded here. The next
missing implication is to make the chosen rational action local.

## 2026-12-29 · 17:01 UTC · Contraction factors

**P09.8 v1 · Proposed.** [Scalar completion](rational.md#statement).
Uses P09.6 `f687705` and the Noetherian assertion of P09.7
`a6851c8`. Conditioned on a unital rational subfield, recovered
under the P09.3 and P09.7 hypotheses, each rational contraction set is
a finite-dimensional algebra over the corresponding completion. Their
restricted product is the whole ring. Zeros, unequal dimensions,
nonmaximal integral tails and nilpotents have not yet been ruled out.
The positive-characteristic proof separates bounded powers using
eventual projections on finite quotients. The next step is a common
dimension and integral-tail theorem using the additive lattice.

## 2026-12-29 · 17:04 UTC · Rational lattice theorem

**P09.9 v1 · Proposed.** [Rank equality](rank.md#proof-of-rank-equality)
and [multipliers](rank.md#multipliers-without-a-simplicity-assumption).
On the type of P09.8 at `ad6e86e`, using its digit unit test, every
discrete cocompact subgroup stable under the rational field has a
single basis spanning all the integral lattices and the infinity
space. Reduction of integral responses modulo each prime is injective.
This supplies the lower rank bound without a product formula.
Multiplier dimension is bounded by the common rank. Equality is
equivalent to one generator over the multipliers and forces that
generator to be a unit even when the multiplier algebra is not a field.
The previous complete snapshot check at `ad6e86e` passed.
Next assemble P09.4 and prove the identification with **all** places
of the reconstructed field, including inseparable rational base changes.

## 2026-12-29 · 17:06 UTC · Globality

**P09.4 v1 · Proposed.** [Globality and actual diagonal](global.md#globality-theorem).
Depends on P09.3 `676f43f` (specified elementary steps only),
P09.6 `f687705`, P09.7 `a6851c8`, P09.8 `ad6e86e`
and P09.9 `c813add`. A ring with Chart and no proper open ideal,
a discrete cocompact response subgroup and irreducible scalar
symmetry forces a global multiplier field, the unit scale and the full
rational tensor ring with determinant product one. A perfect pairing
is unnecessary here. P09.2–3 are one way to produce the subgroup.

**Open refinement P09.10.** Sharp limiting Weyl peaks may be invisible
on every countable probe list after an unknown rescaling. Try instead a
continuous translation visibility with compact translation orbit and
isolated maximum. An averaging sequence of normalised packets should
provide it. Test for uniform convergence on compact sets before
shrinking the packet width. This could preserve information erased by
the pure pointwise limit. Also prove the final local factor theorem
P09.11, arithmetic maps, construction of the controls, and the analytic
adapters. The complete snapshot check at `c813add` passed.

## 2026-12-29 · 17:08 UTC · One continuous joint contrast

**P09.10 v1 · Proposed.** [Continuous reading](visibility.md#one-translation-comparison).
Depends on P09.4 at `c021705`. A single real positive definite
translation contrast with compact translate orbit and isolated maximum
has a discrete cocompact period group. Irreducible perfect-contrast
dilations force the global field. The full contrast fibre is given
on the compact quotient. A countable dense control set determines the
reading. This proof uses neither joint purity nor a supplied diagonal.

Next test whether the topology can itself be erased. On any nontrivial
idempotent summand, a line of unit multiples meets the summand only
at zero. Two complementary masked translation records should therefore
separate all controls. A second-countable locally compact topology
compatible with them ought to be unique by a compact-cover argument.
The existence of a physical approximating family and the distinction
between a pointwise and a locally uniform limit are still required.
The 27 tests and complete snapshot check at `c021705` passed.

## 2026-12-29 · 17:09 UTC · Local recognition strategy

P09.10 committed at `7802db2`, 27 repository tests and complete
snapshot check passed. A stronger candidate for P09.1 replaces a
multiplication gate by two marked reversible operations normalising
the translation family. Use the measured commutator bicharacter to
test which abstract additive maps admit a transpose. The graph of
such a map should be closed in any compatible topology. Take the
commutant of the two normalisers there, and test that it is commutative
and acts freely transitively by evaluation at some cyclic vector.
The topology supporting the observed characters should be unique by
compact covers, even without supplying the compact sets. A second
route to uniqueness uses the joint contrast and two complementary
idempotents on the recovered algebra.

**Unproved forward direction.** On number fields choose a locally
primitive scalar avoiding coincidences at each rational place. In
characteristic $p$ use a generator of the residue field plus a
uniformiser. A second local unit can separate blocks with the same
residue polynomial. One scalar looks insufficient uniformly when too
many degree-one places give identical contraction types. Keep the
chosen operations and forgetting them as distinct comparison types.
Check all these assertions without using a named list of places on
the inverse side.

## 2026-12-29 · 17:11 UTC · Table inverse and topology

**P09.1 v1 · Proposed.** [Control tests](controls.md#signature-and-image-tests),
[topology lemma](controls.md#topology-lemma), ring and comparison proofs.
No theorem needed for the local inverse. Optional separation and joint
comparisons use the stated projections of P09.4 `c021705`, P09.10
`7802db2` and P09.2 `0c87d9c`. Related ideas from P01.1 and
P02.5 are credited there. Two reversible normalisers and closed
commutator tables recover multiplication by an adjointable commutant
test, under commutativity and a free cyclic evaluation test. Among
second-countable locally compact additive topologies making all
columns continuous, there is at most one. Existence, sufficient
normalisers on every global model and compilation from anonymous
refinements are distinct obligations.

Rechecked updated root instructions, overview and current handoff,
interfaces at `c5b5d92`, and integration tests. P02's requested
projection is RingModel.quotients. Outputs requested by P10–P12 are
GlobalField.localization, GlobalField.places and GlobalField.measures.
The strategy note at `da29c3e` was committed at 17:09 UTC. Its
complete workflow check passed. Next prove the arithmetic completion
theorem and construct the forward normalisers.

## 2026-12-29 · 17:13 UTC · Adversarial source check

P09.1 committed at `f08e495` with 27 tests and complete workflow
validation passing. [Source S1](sources.md#s1--a-collision-to-test)
records a local reading of de Smit–Perlis. Their pair suggests an
infinite family with extra residue obstructions at $3$ and $5$ for a
direct nonisomorphism proof. No source assertion imported. The
Iwasawa lead remains unverified. Next prove the absolute-value,
finite-extension and adèle identifications needed before the collision
can be used as a control test.

## 2026-12-29 · 17:14 UTC · Local normalisations

**P09.12 v1 · Proposed.** [Absolute values](absolute.md#rational-places)
uses P09.8 `ad6e86e`, only the digit and lattice-basis arguments.
Rational places, locally compact finite extensions, unique absolute
values, $[E:F]=ef$ and composition of normalised moduli are proved
including inseparable extensions. The complex modulus for Haar
scaling is squared. The next step is P09.13, tensor splitting and
integral tails including the purely inseparable part over a global
field. P09.11 will then identify every factor of the globality theorem
and its ramification tests.

## 2026-12-29 · 17:17 UTC · Every field embedding

**P09.13 v1 · Proposed.** [Scalar extension](extension.md#statement)
uses P09.12 at `e941c55`. The tensor splitting and adelic integral
tails hold for all global field embeddings, including positive
characteristic without a supplied separating parameter. The purely
inseparable part is totally ramified at every place, despite the
finite exceptional set for a global integral basis. Completion and
the tower maps are canonical. Next join this arithmetic proof to
P09.4 at `c021705`, reconstruct the canonical primitive idempotents
and exact local towers, and prove the converse field comparison.

## 2026-12-29 · 17:19 UTC · Canonical places

**P09.11 v1 · Proposed.** [Place theorem](places.md#place-theorem).
Depends on P09.4 `c021705`, P09.9 `c813add`, P09.12
`e941c55`, P09.13 `7754df1`. The final minimal idempotents of the
**whole ring** give exactly all completions. A chosen compact
subring need not yet distinguish them. Recovers the actual
diagonal, normalised valuations, residue and full constant fields,
archimedean types, integer towers and product formula. Conversely every
global field and unit multiple of its diagonal give these ring and
response hypotheses. P09.10 and P09.3 are alternative adapters to
this result. Next implement a sufficient local control pair on all
models and identify all directed field comparisons.

## 2026-12-29 · 17:21 UTC · One or two reversible controls

**P09.14 v1 · Proposed.** [Scalar normalisers](normalisers.md#statement).
Uses P09.1 `f08e495`, P09.4 `c021705` (character separation),
P09.8 `ad6e86e`, P09.11 `2c57a1b`, P09.12 `e941c55`,
P09.13 `7754df1`. One reversible scalar box suffices in
characteristic zero. Two suffice for every function field. One
fails for the full commutant protocol on any field with more than
$p+1$ degree-one places over the prime field. The forward choices
use only local data. They are auxiliary markings. Keeping their
readings restricts the allowed arrow groupoid. Next prove directed
comparisons without requiring the markings to be preserved, and
test the resulting inverse on the S1 family.

## 2026-12-29 · 17:22 UTC · Directed comparisons

**P09.15 v1 · Proposed.** [Arrow theorem](arrows.md#directed-comparison-test).
Uses P09.1 `f08e495`, P09.4 `c021705`, P09.10 `7802db2`,
P09.11 `2c57a1b`, P09.12 `e941c55`, P09.13 `7754df1`
and P09.14 `b0c67e5`. Additive substitutions with transpose,
frame, scalar intertwining and perfect-response preservation give
all field embeddings modulo target-field scales. The full scale
composition, stricter contrast and box markings, and existence of a
contrast extension for one arrow are explicit. No physical channel
asserted. Next test an actual collision and the impossibility of
countably many sharp queries under an unknown scale.

## 2026-12-29 · 17:24 UTC · Actual local collisions

**P09.16 v1 · Proposed.** [Octic family and obstruction](collision.md#an-octic-family).
Source design S1 `29bb21a`, no imported arithmetic result.
Uses P09.12 `e941c55`, P09.13 `7754df1`, P09.11 `2c57a1b`
and P09.15 `3c5d369`, with P09.1, P09.3 and P09.10 as the
specified view options. The fields defined by $X^8-a,X^8-16a$ for
$a\equiv-1\bmod32$ of valuation one at $3$ and $5$ have isomorphic
adèle rings but cannot have aligned perfect responses. All local
maps including the one at $2$ are proved in the note. No
class-number computation. The conclusion about one joint family is
at the level of comparison types. Next supply normalisable preparations
and the exact difference between continuous and sharp point tests.

## 2026-12-29 · 17:26 UTC · Additive character torsor

**P09.17 v1 · Proposed.** [Self-duality](characters.md#statement-and-choices).
Uses P09.4 `c021705`, P09.9 `c813add`, P09.11 `2c57a1b`,
P09.12 `e941c55` and P09.13 `7754df1`. A nonzero rational-base
linear functional and the explicit rational characters give an
additive self-duality with $K^\perp=K$ in every characteristic.
All perfect choices trivial on the diagonal form a $K^\times$-torsor.
For a general idèle coefficient $c$, the line dual to $bK$ is
$(cb)^{-1}K$. Reversing only one local sign in characteristic other
than two preserves local perfection and spoils global triviality.
Next fix self-dual Haar measures and prove the Fourier and Poisson
identities with their full domains and limits.

## 2026-12-29 · 17:29 UTC · Actual Fourier and displacement operators

**P09.18 v1 · Proposed.** [Haar and Fourier](fourier.md#statement-and-domain),
[domains](fourier.md#operators-domains-and-composition). Uses P09.11
`2c57a1b`, P09.12 `e941c55` and P09.17 `0af29ce`.
The normaliser application uses P09.1 `f08e495` and P09.14
`b0c67e5`. The character conductor fixes the self-dual Haar
weights. Inversion and Plancherel, the regular unitary comparisons
and the self-adjoint translation and modulation domains are proved
on a common Schwartz–Bruhat core. A coordinate change by idèle $a$
multiplies the measure by $|a|^{1/2}$. Next prove Poisson summation
on that domain, including the lattice mass, and give physical
preparations with controlled limits.

## 2026-12-29 · 17:31 UTC · Poisson comparison and the two modes

**P09.19 v1 · Proposed.** [Comb and covolume](poisson.md#statement),
[zero terms and uniform tails](poisson.md#the-two-subtraction-modes).
Uses P09.9 `c813add`, P09.11 `2c57a1b`, P09.13 `7754df1`,
P09.17 `0af29ce` and P09.18 `677626d`. Proves the Poisson
identity and absolute convergence with fixed-stage uniformity, the
covolume for every orientation and line, and uniform rapid decay after
the two zero-mode corrections. The comb is unbounded on the test
space in the Hilbert norm. This does not construct the P12 norm.
Next separate the normalised vector limit of the displacement words
from renormalised test amplitudes giving the comb.

## 2026-12-29 · 17:33 UTC · Owner stop handoff

**Stopped. P09 remains Open. All work is unreviewed.** No new proof
started after the stop. Last saved result is P09.19 at `c2d2328`,
[Poisson and the two subtraction modes](poisson.md#the-two-subtraction-modes),
through ⟨1⟩4 and QED. At that commit 27 unit tests and the complete
workflow check passed. These checks cover the notebook, not the proofs.
Review queue includes the globality chain P09.6–9, P09.4, P09.11–13,
the control and arrow tests, and the analytic chain P09.17–19.
Only a different model can provide the required signed review.

**Exact gap and restart.** P09.10 at `7802db2` assumes an exact
continuous joint contrast. P09.2–3 assume a limiting word law.
P09.18 at `677626d` supplies the regular operators and P09.19 a
distribution. There is still no proved preparation sequence tying
those hypotheses to finite physical resources. On resumption start
with the continuous reading, then the sharp word and comb limits.
The anonymous P02 quotient adapter, relative filtration and full
trace, norm and downstream comparison records also remain unfinished.

**Unproved scratch saved at stop.** For a positive definite contrast
try Gram vectors $u_x$ on increasing boxes $B_n$ and the normalised
field $1_{B_n}(z)u_{-z}/\sqrt{\mu(B_n)}$. Check compact-uniform
translation overlap, finite cell approximation and ancilla cost.
For a separate forward construction try translates of a common pulse
over finite Følner subsets of the response line. First hold the pulse
width fixed, then compare with shrinking supports. Distinguish the
normalised Weyl limit from the amplitude rescaling by the square root
of the number of centres divided by the integral of a unit pulse.
Check Fourier insertions on open words separately from conjugation.
A possible refinement averages densities over the countable
multiplicative stabiliser and tests a scaled Fourier projection.
Countably many sharp queries may miss all peaks after unknown scaling.
None of these ideas is a result or an instruction to resume now.
