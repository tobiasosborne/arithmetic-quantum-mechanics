# P08 · Purity from physical cuts

## Opening ledger · 2026-12-29 UTC

**Assignment.** Persistent P08 prover, Astra. Write only in this directory.
P08 is **Open**. Proof drafts here are **Proposed** pending signed review
by a different model. No inherited claims or reviews.

**First typed goal P08.1 (Open).** For every smooth projective geometrically
connected curve C over a finite field of order q, construct from allowed
physical preparations and cut comparisons a positive inner product on
projected correspondence states. Show that reflecting and gluing the graphs
of Frobenius iterates gives the signed, degree-corrected scheme intersection,
with all inseparable factors. Identify the induced operator and its adjoint
on an indexed primitive space that retains every multiplicity. Normalized
unitarity must follow from the construction without spectral input.

**Available inputs.** Shared main observed at `168c0cf`, root instructions,
current handoff and preserved proposal. The standing brief has appeared.
The register, interface file, phase card, formalisation notes and test suite
were absent at opening. Recheck as installed. P06 and P07 primitive spaces
and P12 global pairing are interfaces to reconcile, with no imported proof.

**Remaining obligations.** Produce an independent construction, distinguish
closed moments from open probes, supply functoriality in towers and under
correspondences, then extend to separated cohomological weights in higher
dimension. No purity theorem, Gram positivity for arithmetic data or
decomposition into prescribed roots may supply the mechanism. Record exact
limits of any obstruction and pursue the strongest surviving alternative.

**Next step.** Read the live brief, proposal sections 01, 02, 07, 08, 09
and 13 and the workflow. Type the cut data and the first missing comparison.
Checks at opening cover the checkout and path only. No proof yet.

## 16:47 UTC · First design

Opening commit `2b849423589849eb57e2bee08c49764dfbf9f07d`. Read the
standing brief, [interfaces](../../../INTERFACES.md) v1, register,
formalisation notes, sister workflow read-only and proposal §§1–3, 5–9,
13–14 at `5af2b68`. P08.purity@1 has no programme import. J.cut@1 and
J.norm@1 require independent comparisons. The phase card is pending.

**P08.2 (in progress).** For a family of finite two-differential codes
indexed by a free abelian group, filter a common superposition by testing
whether random cycles are boundaries. Translate by twice the desired label
and take rescaled differences. A midpoint identity should give the additive
cut and its norm. No evaluation of the code dimensions by the controller.
Use a vanishing regulator to cover redundant lists.

**P08.3 (open).** On a product of curves, encode tensor powers of separately
degree-zero line bundles, twisted negatively along one curve and positively
along the other. The intended code measures first coherent cohomology.
Two vanishings and the Euler characteristic should give the midpoint
identity with negative intersection. Need an independent finite presentation
and proof of gauge invariance. A code is an additional physical resource
until its construction from allowed comparisons is proved. A scalar cut is
still short of indexed multiplicity and arrow recovery.


## 16:48 UTC · Comparison contract and first proposed proof

Read the installed [card](../README.md). [P08.2](code-cut.md#p082--translated-preparations--v1--proposed)
v1 is **Proposed**, pending review. Dependencies none. The enlarged
P08.code@1 needs coherent access to finite cycle and boundary predicates,
translations, controlled filters and interference. Under base-independent
second differences of the code dimension, ⟨1⟩1–6 construct one state per
resolution and recover the additive marked cut by physical differences.
No precomputed dimension, Gram entry or spectrum enters the circuit. Cost
includes up to $N^{N(2s+8)}$ trials per branch and a herald. Review the
probability-to-amplitude conversion, padding and order of limits first.
The test suite was absent. The next step is P08.3, the geometric construction
and proof of its midpoint law for all curves. The common raw cut does not
by itself resolve multiplicities. Keep P08.1 open.

## 16:52 UTC · Geometry compiler

P08.2 pinned at `22ee654f65d660f362685cf8d07429d7a5adfa6a`.
[P08.4](compiler.md#p084--homogeneous-polynomial-compiler--v1--proposed)
v1 is **Proposed**, using [CS1–CS3](sources.md#coherent-geometry).
Given projective equations and graded module presentations, steps ⟨1⟩1–5
generate the predicates by finite polynomial operations. Step ⟨1⟩6
explains the invariant dimension through extensions. No dimension oracle.
This replaces a preliminary idea involving an unspecified large twist
and its full section spaces. The resolution identifies a computable finite
complex in every positive degree. Review the top-row indices and kernel
elimination. The test directory is still absent. The first staged
whitespace check for P08.2 caught a trailing blank line, repaired before
commit. Read the [programme](../../../PROGRAMME.md) as installed.
Next prove P08.3 using the pinned [coherent sources](sources.md).

## 16:55 UTC · Physical negative intersection

P08.4 and its source record are pinned at
`deb62a80d95f4ff2b875ad95268cef32f9aec410`.
[P08.3](surface.md#p083--products-of-two-curves--v1--proposed)
v1 is **Proposed**. It uses P08.2, P08.4 and CS1–4, V1–4, D1 and C1
in [sources.md](sources.md#coherent-geometry). Steps ⟨1⟩1–3 project
off both ruling classes by restrictions and tensor operations.
Step ⟨1⟩4 places cohomology in degree one by an opposite-sign twist.
Steps ⟨1⟩5–7 identify the additive cut with negative projected
intersection on *all* pairs of smooth projective geometrically connected
curves. The construction uses geometric presentations, coherent
finite tests and a limit. Its algebraic null space is numerical
triviality after projection. This is a correspondence space only.
Review the independent preparation in P08.2 and the twist and projection
here. P08.1 needs the graph calculation next, then full indexed cuts.
The newly installed suite passed 11 tests. No result on classical RH,
finite-field RH or the Hodge index inequality was used.

## 16:58 UTC · Graph form, adjoint and rejection

P08.3 at `9e7a182730bb723361dbfeec157ef7befb537d1f`.
[P08.5](graphs.md#p085--the-graph-cut-and-its-step--v1--proposed)
v1 is **Proposed**, using P08.3, V1–5, C1–2. Step ⟨1⟩3 keeps the
whole equalizer scheme, ⟨1⟩4 gives the form and sharp point bound,
⟨1⟩5 gives the inverse and adjoint on all geometric arrow labels.
A coefficient Frobenius is essential away from base-defined labels.
[P08.6](graphs.md#p086--a-forbidden-response-and-a-rank-warning--v1--proposed)
v1 is **Proposed**, using P08.5 and P08.2. It rejects the page 9
response by a single signed coherent sum and proves rank collapse
for the repeated factor including degree-two base change. These
statements concern candidate coefficients. They do not assert the
companion's orbit counts or identify a curve by its equation.

Next build the full action and integral multiplicity spaces. Credit
P06's [16:47 lead](../../06-motives/astra/README.md) at `b5a986f`
on high symmetric powers and two Jacobians. Investigate an independent
multilinear vanishing proof by weighting each coordinate in both
Abel maps and extracting one coefficient. No P06 or P07 output is
imported. Review the geometric alphabet and all limit normalizations
before using these proposals.

## 17:02 UTC · Finite span inputs

The graph note at `99257f2ebe90f16cd45b17057edc88c80b92d536`
passed 20 shared tests, scoped links and the complete committed workflow
check. [P08.7](spans.md#p087--finite-spans-with-scheme-lengths--v1--proposed)
v1 is **Proposed**, using P08.3, P08.4 and
[finite span sources](sources.md#finite-span-gluing). It gives an
effective arrow label on supplied finite algebra tables, with a proof
that these span every projected numerical divisor space on curves,
including over each finite base. Step ⟨1⟩2 uses the zeroth Fitting
ideal and ⟨1⟩3 keeps its generic lengths. Review the local presentation
and tensor-product gluing. The remaining composition obligation is to
descend from raw spans to the null quotient. Next prove the contraction
identity on products with spectator curves and then the integer rank
law by weighted Jacobian maps.

## 17:04 UTC · Null ideal and cyclic contraction

P08.7 at `212982ac12c6cd01b44c57b9b2aaac2127e5b9ec`
passed 26 shared tests and scoped links.
[P08.8](gluing.md#p088--contraction-and-the-positive-trace--v1--proposed)
v1 is **Proposed**, using P08.7, P08.3, P08.5 and V3–4, CH1. The
contraction in ⟨1⟩1 handles spectators and nonreduced fibre products.
Steps ⟨1⟩2–4 evaluate every projected cyclic intersection by minus
the trace of the composite. Steps ⟨1⟩5–7 prove ideal descent, both
adjoint laws and $F_D X=(\sigma X)F_C$ on geometric arrows. No
semisimplicity input. Check carefully the two uses of flat push-pull
and the sign for a single cycle. Integer trace of minimal projections
is the next unresolved implication.

## 17:06 UTC · Integral trace bound

P08.8 at `9ed3720cf27c87f0cdb65d75be1cee5751b70115`
passed 27 shared tests and scoped links.
[P08.9](integrality.md#p089--a-determinant-bound-from-two-weighted-sums--v1--proposed)
v1 is **Proposed**, using P08.8, P08.3, V3, V6 and
[Milne J1–2 and A1](sources.md#integer-trace-without-cohomological-eigenvalues).
For every endomorphism, the trace exponential terminates in degree
at most $2g$. Two weighted sums into $J\times J$ and the coefficient
of a squarefree monomial select permutations. Each cycle gives one
negative trace. Hence projection traces are positive integers and
self-adjoint elements satisfy a polynomial of bounded degree. Check
the sign and conventions of J2, the repeated-index pullback, the
disjoint cycle factorization and the $k=0$ coefficient in ⟨1⟩6.
No Tate theorem, Weil cohomology, positivity on a Jacobian or spectral
data were used. Next convert projections to physical column probes and
prove the fibre of choices simultaneously across towers.

## 17:09 UTC · Primitive Hilbert space

P08.9 at `9aed68a7e1d3626c13eb878853493f321d7a06af`
passed 27 shared tests and scoped links.
[P08.10](indexed.md#p0810--indexed-fillings-and-the-actual-step--v1--proposed)
v1 is **Proposed**, using P08.5, P08.8 and P08.9. Its ⟨1⟩1–5
build the primitive $2g$-dimensional cut from actual arrow columns
with fresh orthogonal controls. Steps ⟨1⟩6–7 give the normalized
step, full finite-field tower, covariant arrows, adjoints, trace
comparison and exact natural unitary freedom. This meets the algebraic
curve portion of P08.1 on the stated geometric presentation and control
premises. P06.2 at `2f44064` is a comparison, never a premise.
Do not infer that identified individual control labels were present
in anonymous input. Review that distinction and the simultaneous
choice over the geometric union. Next give a finite query method for
relations, cumulative success accounting for unknown input columns,
and a proof of the exact deficiency of graph-only probes.

## 17:12 UTC · Finite control

P08.10 at `cf1610d5e8fa98a0da1546a092db016095675399`
passed 27 shared tests and scoped links.
[P08.11](finite-control.md#p0811--finite-control-without-closed-time-traces--v1--proposed)
v1 is **Proposed**, using P08.2–4 and P08.7–10. Null tests alone
recover the finite generated table. The selected projection norms then
determine integer flag sizes. No supplied roots or counts. For any
fixed circuit the rescaled physical blocks converge in norm with
the product of herald factors in ⟨1⟩7. These factors can vanish in
the limit. The calculation does not make an arbitrary finite generating
list complete for the geometric category. Review the error model
for threshold tests, the shared vacuum in ⟨1⟩5 and the distinction
between deterministic limiting operators and heralded finite blocks.
Next classify graph-only deficiency through base changes, then test
whether full finite-field span access removes the need for extra flags.
The separate higher-weight direction is to examine Deligne's tensor
amplification for an independent positive open implementation.

## 17:14 UTC · Exact scalar loss

P08.11 at `3629279a24b30b1015a2eaf5c9faa6d63985421e`
passed 27 shared tests and scoped links.
[P08.12](coalescence.md#p0812--exact-cyclic-defect-and-simultaneous-marks--v1--proposed)
v1 is **Proposed**, using P08.10–11. The minimum simultaneous
open probe count is the largest total multiplicity in a root-of-unity
ratio class. Steps ⟨1⟩4–6 give a crude finite power, a rank-only
selection and descent of every geometric arrow class to a bounded
extension. No saturation theorem is needed for containment. Next prove
the numerical kernel by bounded-degree sections, then compare with
Jacobians and test fullness using only post-construction external
algebra results.

## 17:15 UTC · Change of route for the null kernel

P08.12 at `4e7d9c15edf4d9da4008f8f653b676ec4ba886be`
passed 27 tests. **P08.13 in progress.** The bounded-degree section
approach would at best first give torsion. A sharper argument is
available. Choose a line $M$ of degree $g_D-1$ on $D$ with no
cohomology, arranged so that its twist by a prescribed nontrivial
degree-zero line acquires a section. A nontrivial fibre of a normalized
correspondence then injects a vector into first cohomology on the
surface. Vanishing at one anchor kills both outer degrees for every
word, even after changing the first-factor twist. The empty code has
dimension zero. A null filling should therefore have genuinely trivial
normalized line. This would give Boolean relation tests with no
probability comparisons. Need check the exact sequence and the
all-fibres-to-global step.

## 17:16 UTC · Exact null detection

[P08.13](kernel.md#p0813--one-acyclic-twist-and-an-exact-boolean-test--v1--proposed)
v1 is **Proposed**, using P08.3–4, CS1, V1–4, V6, C1, D1 and J1,
with P08.8 and P08.11 only for the adapters. A single acyclic twist
gives actual code dimension $-R^2/2$ over every word. Steps ⟨1⟩4–6
prove that a null integral correspondence has **trivial** normalized
line. A finite existence predicate now replaces the comparison of two
probabilities in the selection algorithm. Check the initial choice
of acyclic lines, the tower of fibre restrictions, J1 orientation
and the sign of the final Boolean bit. No bounded-degree enumeration
is needed. Next compare effect on degree-zero divisors through finite
flat gluing, then prove the full algebra result separately from
purity.

## 17:19 UTC · Jacobian comparison

P08.13 at `795985a89e9437bc9ee5f38b55aa930517d0c098`
passed 27 tests and scoped links.
[P08.14](jacobian.md#p0814--covariant-comparison-and-determinant-degree--v1--proposed)
v1 is **Proposed**, using P08.7–10, P08.13, V3–5, J1–4 and A1–2.
Integral geometric spans give Jacobian maps with the correct orientation,
rational descent and polarized adjoints. The determinant equals the
degree on integral endomorphisms by the top, nonvanishing coefficient
of the same weighted intersection formula. Review the finite-fibre
calculation and inversion sign in ⟨1⟩6. This is a comparison after
construction. Tate is still absent here. Independently checked
[optional source T](sources.md#jacobian-comparison-after-construction)
from the P06 locator for a separate fullness theorem. Next prove that
full finite-field access already realizes every Frobenius intertwiner
and removes the extra copy register.

## 17:21 UTC · Full finite-field comparison

P08.14 at `e97587659decba50634c38d07164c77116d4f066`
passed 27 tests and scoped links.
[P08.15](fullness.md#p0815--fullness-and-a-stopping-certificate--v1--proposed)
v1 is **Proposed**, using P08.10–14 and, only in ⟨1⟩2, the
[separate source T](sources.md#jacobian-comparison-after-construction).
This gives every complex Frobenius intertwiner, an intrinsic $2g$
subspace of endomorphism fillings without extra copies, unitary stage
comparisons and a terminating search using only Boolean relations
and genus. Review centre and size, field of definition of connectors,
and certificate enumeration. P08.2–14 retain their independent scope.
Next document the exact joins, including the local function-field
comparison, then attack higher-dimensional weights and families.
No numerical RH input or pre-existing primitive space is being used.

## 17:25 UTC · J.cut@1 direction and normalization

P08.15 at `663cf5d00706f1674afbb133e750d387410ad668`
passed 27 tests, scoped links and the complete workflow snapshot.
[P08.16](joins.md#p0816--a-conditional-adapter-for-jcut1--v1--proposed)
v1 is **Proposed**, using P08.8, P08.10, P08.14, A3/J1/C4 and
the separately named **hypotheses** H06 or H07 in that note, with
all their pinned promises. It compares all survivor maps before
closing. **Interface request for J.cut@1.** P07 pullback time and
P08 forward time require a contragredient conversion if both names
are retained. The direct same-span convention fails already on a
smooth plane cubic by ⟨1⟩6. For exact cut/merge dagger use the
group-order metric of ⟨1⟩5. No microscopic identification or
continuous adic embedding follows. Next compare the independent
function-field local formula on the actual continuous test space,
retaining periodic pole families.

## 17:28 UTC · All finite Galois probes over curves

P08.16 at `8c654290277c9d80e1ec44f381e83aaefca6c6c1`
passed 27 tests and scoped links.
[P08.17](covers.md#p0817--finite-galois-probes--v1--proposed)
v1 is **Proposed**, using P08.5, P08.7–8, P08.10, P08.11 for costs
and the listed sources. It extends the primitive cut to every supplied
smooth finite Galois curve cover, allowing changing constants. Step
⟨1⟩4 derives positive-delay local terms on inertia invariants. Step
⟨1⟩5 proves the conductor law from the self-intersections, all higher
jet lengths and the trivial probe. No external conductor or Artin
theorem. Check both character inversions, the equal-time subtraction
and the distinction between coefficient and scheme action on jets.
Next supply the exact P12.13 tail certificate and mapping-torus
comparison, including arbitrary finite monodromy and the effect of
successive extensions.

## 17:30 UTC · J.norm@1 with a finite place-side bound

P08.17 at `d3a76e3d0e5bcc3086a10765b2538e8bc278b6ac`
passed 27 tests and scoped links.
[P08.18](periodic.md#p0818--place-filter-polarized-norm-and-towers--v1--proposed)
v1 is **Proposed**, using P08.17 and P08.11 for finite costs.
Steps ⟨1⟩1–7 give the exact finite tail certificate, independent
polarized graph norm, periodic pole-removing domain, and full
constant-field change. The local side needs the conductor data,
including a ramification exhaustion certificate and the component
boundary wire. Step ⟨1⟩8 is conditional on H12, P12.13 at
`bd3b4f8` and P12.14 at `f263b0a`. It compares all
multiplicities and states the phase-block choices not fixed by
scalar data. Next check induction through ramified subcovers, then
the full higher-weight problem.

## 2026-12-29 · 17:33 UTC · Owner stop handoff

Research stopped immediately on receipt of the 17:32 UTC instruction.
**P08 remains Open. All notes unreviewed.** Last complete proposed
argument P08.18 ⟨1⟩7 at `6307830a54531c9f81986e3b726d3177099c0f14`
has the local filter and positive function-field norm through constant
extensions. Step ⟨1⟩8 retains H12. That revision passed 27 shared tests
and scoped links. No mathematical review has been performed.

[P08.19](induction.md) is **Incomplete**, preserved as written before
the stop. It uses P08.17–18. Restart at ⟨1⟩1 with its disconnected
base change, then check the local parameter and quotient identities
in ⟨1⟩4–6 before relying on any induction or inflation claim. No
higher-dimensional all-weight mechanism, general family transport
or anonymous-device access to the geometric presentations has been
established. The unstarted higher-weight lead was tensor amplification
in Deligne, Weil I §§3, 6–7. No step relies on that lead. No source
copies or private scratch committed. See the preceding dated entries
for the exact curve claims, comparison hypotheses and review queue.
