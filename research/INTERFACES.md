# Interfaces for parallel research

**Version 1 · 29 December 2026.** A port names a mathematical contract.
Every port and every join below is a target. A matching name supplies no
theorem. The [standing brief](BRIEF.md) applies throughout. The
[phase index](phases/README.md) links every provider and ledger.

## What crosses a boundary

Use these shared definitions as notation. Existence, positivity, completeness
and reconstruction are separate proof obligations. Specify any extra structure.

| ID | Shared definition | Required choices |
| --- | --- | --- |
| D.Law | A signature Σ, typed inputs and outputs, open diagrams A → B, gluing, parallel product, adjoints, refinements and closed readings W | Fix generators before the instance. Separate probabilities, complex amplitudes and any other scalar sort. List allowed preparations, copy access and calibrations. |
| D.View | The restriction diagram of available tests and groupoids of compatible recalibrations | Specify marked roles, allowed permutations, phase and orientation, topology, precision and the action on all wires. Keep restriction maps and stabilizers. |
| D.Map | A comparison of theories on objects and operations with structural isomorphisms and a specified list of preserved readings | For a space arrow f from X to Y, the probe pullback f* takes E(Y) to E(X). A ring arrow R → S induces Spec S → Spec R. Distinguish directed substitutions from invertible recalibrations and from covariant actions of correspondences. |
| D.Cut | At boundary b, fillings in the linear span of histories from the unit to b, together with a rule for closure | With inner products linear in slot two, test B(a,c) = W(a†c). Declare a trace radical, Gram null space and physical quotient separately. |
| D.Place | Refinement systems, local topologies and comparison data across places | Declare lattice, character and measure conventions, permitted cross-place access and limits. A finite list of quotients carries no implicit global diagonal. |
| D.Factors | A family, local factors, bad places, normalizations, completion, involution and test domains | Specify which fields exist in the input. Mark unknown continuations, polar terms and zero information. For geometric weights w state the Frobenius convention before scaling by q^(−w/2). |
| D.Source | A statement with precise hypotheses, versioned source and an interpretation in the local notation | Pin theorem, page or declaration, definitions, URL and revision or digest. Separate formal checking, external report, local replay and the mathematical bridge. |

For a port `Pnn.name@1 : A -> B` the card defines the input record A and
the required output B. Read this as a universal, possibly dependent problem.
On arbitrary raw data return the image test and either a witness with its
**whole fibre** of ambiguity or a checkable failure. If deciding membership
is itself impossible, distinguish a mathematical criterion from an effective
test and identify the missing information. On a promised domain give the
construction and prove the promise is sufficient. Include identities,
composition, naturality and every change of coefficients or base used.
An existence theorem and a reconstruction algorithm carry different claims.

## Record for a reusable claim

Put the following fields together in the phase note or ledger and link them
from the local claim ID. A proof may implement several fields of a port.
Name the fields it leaves open. Give a separate record to an incompatible
replacement, an obstruction, a conditional corollary or an adapter.

| Field | What a consumer must be able to recover |
| --- | --- |
| Identity | Local claim ID, revision, file and section, author, date, exact port version and implemented fields. Label an independent new port proposed, with a new name. |
| Domain | Quantified types and ranges, scalar sorts, hypotheses, allowed observables and resources, excluded oracles, and order of choices. |
| Arrows | Source, target, variance, action on generators, composability, identities, units, adjoints and coherence witnesses. |
| Equivalence | Gauge action, markings, kernel, quotient and retained automorphisms. Say whether equality is exact, up to isomorphism, in distribution or within a stated error. |
| Output | Typed witnesses, image and inverse, uniqueness or fibre, universal property, effectivity and bounds. Separate all independent conclusions. |
| Depends | Each dependency ID and pin, exact projection used, substitution for its variables and proof that its hypotheses hold here. Include the transitive open assumptions. Write “none” when empty. |
| Laws | Comparison diagram on objects and arrows, units and composites, including scalars, base change, duals, limits and cumulative errors as applicable. |
| Adapter | Map from the produced type to the consumed one, hypotheses and cost of conversion, forgotten information and a round trip or defect witness. |
| Tests | One obstructed input and one nontrivial composite. State the expected observation and why this test could fail. Link the proof or mark the test diagnostic. |
| Evidence | Lamport steps, source pins, pending gaps and latest checks. Cite the register and signed verdict for any reviewed scope. |

Classify **each use**, even within a single note.

- **Definition** uses a `D.*` convention or a pinned local definition. There
  is no implication from a definition to existence of a model.
- **Hypothesis** names the missing field, including any conjectural port or
  proposed claim used conditionally. State and retain it in the conclusion.
- **Local proof** references a prior numbered step or pinned local claim,
  inheriting every assumption and its review status. A draft can support a
  proposed argument. Other phases must retain its conclusion as a hypothesis
  until admitted.
- **Reviewed input** needs the exact register ID, commit, file, section,
  signed different-model verdict and checked hypotheses. **External input**
  needs D.Source and an explicit application. A supplied theorem leaves
  the construction of any claimed physical interpretation to its consumer.
- **Comparison only** identifies independently constructed objects or a
  proposed test. If its truth enters a proof, reclassify the use.

## Contract graph

Each line gives the provider to the left of the bar and conditional imports
to the right, with their expected output types. A dash means no programme
import. Arrows of *logical dependence* run from the left to the right here.
These are hypotheses for applications, **never launch gates**. Each prover
can immediately quantify over the listed records, use just the required
fields, and attack their construction independently. A narrower theorem
replaces an import only after proof of the required restriction or extension.

```contracts
P01.duality@1 : Law -> Duality | -
P02.rings@1 : RingLaw -> RingModel | -
P03.geometry@1 : GeometricLaw -> Geometry | P02.rings@1 : RingModel
P04.physics@1 : Network -> Prediction | P02.rings@1 : RingModel, P03.geometry@1 : Geometry, P05.absolute@1 : Apparatus
P05.absolute@1 : ComparisonSite -> Apparatus | -
P06.motives@1 : CutLaw -> Motive | P03.geometry@1 : Geometry
P07.graded@1 : HistoryLaw -> Complex | P05.absolute@1 : Apparatus
P08.purity@1 : ResponseLaw -> Pairing | -
P09.adelic@1 : JointLaw -> GlobalField | P02.rings@1 : RingModel
P10.descent@1 : MarginalLaw -> Obstruction | P09.adelic@1 : GlobalField
P11.reciprocity@1 : LegLaw -> Matching | P03.geometry@1 : Geometry, P09.adelic@1 : GlobalField
P12.analytic@1 : LocalDynamics -> NormModel | P09.adelic@1 : GlobalField, P11.reciprocity@1 : Matching
P13.transfer@1 : SourceFamily -> Transfer | -
```

Keep assumptions acyclic. In particular P06, P07 and P08 construct their
objects independently. None may use a promised identification with either
other output to prove the same identification. P12 can prove a comparison
conditional on analytic facts but cannot use P13's positivity or a list of
zeros to define its structural norm. P13 requires no output of P12.

### What each consumer actually needs

These are field names for referring to parts of the existing records.
For each application state which fields suffice. A given local input may
instantiate a field directly, leaving its recovery from anonymous data
open. The third column is a conversion to be proved by the consumer or
by a separate adapter. A field name carries no implicit implementation.

| Consumer | Projection of the provider | Missing conversion for this application |
| --- | --- | --- |
| P03 | `P02.rings@1` · `RingModel.charts` | Turn finite charts and overlap arrows into compatible geometric probes, retaining nilpotent directions. |
| P04 | `P02.rings@1` · `RingModel.instrument` | Realize a weighted transmission, failure outcome and environment on the allowed local network. |
| P04 | `P03.geometry@1` · `Geometry.invariant` | Turn a reconstructed invariant into a prediction well defined on the whole fibre under role erasure. |
| P04 | `P05.absolute@1` · `Apparatus.process` | Compile a natural process using the actual controls, support, calibration and precision budget. |
| P06 | `P03.geometry@1` · `Geometry.presentations` | Convert chart changes and geometric maps to open gluing operations, without supplying their cohomological action. |
| P07 | `P05.absolute@1` · `Apparatus.exchange` | Implement each permutation on histories, with its scalar and evaluation kernel. Derive statistics separately. |
| P09 | `P02.rings@1` · `RingModel.quotients` | Assemble inverse systems of quotient maps, then recover the limit topology and place labels. |
| P10 | `P09.adelic@1` · `GlobalField.localization` | Transport point data along recovered field embeddings and orient the local comparisons without supplying their invariants. |
| P11 | `P03.geometry@1` · `Geometry.covers` | Lift the cover and refinement diagrams to simultaneous, coherently framed transport on several legs. |
| P11 | `P09.adelic@1` · `GlobalField.places` | Identify local levels, completions and ramification on both sides of the comparison. |
| P12 | `P09.adelic@1` · `GlobalField.measures` | Convert the oriented places, characters and measures to local delays and archimedean normalizations. |
| P12 | `P11.reciprocity@1` · `Matching.local` | Convert the local modification action to the return operator on the required invariant wire before taking traces. |

## Integration schedule

Joins are open comparison theorems for later human or advisor integration.
Inputs here are candidate records, including any assumptions they carry.
Only assembly waits. Provers may develop each side and a conditional
comparison now. No join discharges its own dependencies.
The [integration tests](contracts/joins.md) specify the common domains,
comparison maps, failure cases and observable distinctions for each result.

```contracts
J.space@1 : Reconstruction | P01.duality@1 : Duality, P02.rings@1 : RingModel, P03.geometry@1 : Geometry, P05.absolute@1 : Apparatus, P09.adelic@1 : GlobalField, P10.descent@1 : Obstruction
J.physics@1 : OperationalTest | P04.physics@1 : Prediction, P05.absolute@1 : Apparatus, P02.rings@1 : RingModel, P03.geometry@1 : Geometry
J.cut@1 : PositiveComplex | P06.motives@1 : Motive, P07.graded@1 : Complex, P08.purity@1 : Pairing
J.transport@1 : GlobalMatch | P09.adelic@1 : GlobalField, P10.descent@1 : Obstruction, P11.reciprocity@1 : Matching, P06.motives@1 : Motive
J.norm@1 : PhysicalFormula | P12.analytic@1 : NormModel, J.cut@1 : PositiveComplex, J.transport@1 : GlobalMatch
J.transfer@1 : ComparedFormula | P13.transfer@1 : Transfer, J.norm@1 : PhysicalFormula
J.programme@1 : Synthesis | J.space@1 : Reconstruction, J.physics@1 : OperationalTest, J.transfer@1 : ComparedFormula
```

- `J.space@1` — Identify the finite, geometric and global realizations of one language. Compare reconstructed point groupoids with the actual image of the marginal functor.
- `J.physics@1` — Compile a recovered arithmetic arrow to a physical process with the promised local resources and an error bound stable under composition.
- `J.cut@1` — Identify graded survivors with primitive cuts isometrically, preserving multiplicities, correspondences, Frobenius powers and adjoints.
- `J.transport@1` — Identify the reconstructed places and torsors on both sides, match joint probes with correspondence actions, and compare defect phases including ramification.
- `J.norm@1` — Match independent gluing forms and distributions with fixed measures, subtractions and dense domains, first in function fields and then across the stated extensions.
- `J.transfer@1` — Compare the independently built physical model with the externally deduced form on a common test space, retaining any pole corrections and missing inputs.
- `J.programme@1` — Prove the two routes from anonymous inputs to every common closed experiment agree on objects, arrows and families, and identify the physical restrictions they force.

**Substitution test.** Pin the producer and consumer. Match their bases,
accessible data, directions, normalizations, equivalences, domain of
definition and all remaining assumptions. For covariant actions exhibit
a natural adapter α with α_Y F(f) = G(f) α_X. Reverse the indices for
pullbacks. Check identity, two composable arrows and both orders of a
base-change square. Compose adapters with their actual precision and success
weights. Compare independent routes on arbitrary open contexts before
closing them. Identify any added choice or invisible kernel. An adapter
is itself a claim and needs the same proof and review.

**Change rule.** Preserve previous pins. Propose a revised signature,
version and migration in the owner's ledger, name all affected consumers
and supply a compatibility theorem or counterexample. Retain the old
assumption until the advisor accepts a migration. A dependency on the same
conclusion through an adapter, a weakened spelling or a later join is still
circular. Factor out a common definition or prove one direction independently.
The graph is a declaration check. Only a mathematical review can decide that
the declarations tell the whole story.

## Opening adapters

The [ledgers](phases/README.md) at `b60c807653748f7679210fdfd52aadca1cd0c108`
already use several distinct signatures. These are the first missing
comparisons at that snapshot. Each row describes an obligation, with
no assertion that the conversion exists or that the draft is correct.
Keep an enriched apparatus in a separate proposed port until its cost
or equivalence is proved.

| Phase | Earliest boundary to resolve before substitution |
| --- | --- |
| P01 | Realize the draft's displacement controls, equality of records and common refinements using anonymous readings. Specify which observables a noninjective substitution can preserve. |
| P02 | Convert anchored projector cycles to a chart-independent directional law. Show which doubled-register displacements P01 can actually use. A chosen anchor needs a gauge-independence test. |
| P03 | Relate the proposed three-measurement product law to the four-role pencil. Supply a compiler or identify the extra operations and retained markings. No inference about one vocabulary follows from the other alone. |
| P04 | Convert a restriction diagram of local matches to actions on one common tensor product before testing code coherences. Bound the calibration and localization costs of the conversion. |
| P05 | Compare covariance on all preparations with what sparse supplied preparations enforce. Separate changing a laboratory, padding a carrier and extending the scalar ring. |
| P06 | Compare all-context nullity with the positive state radical on the chosen cuts, including new closings after extension of the base. Show that the geometric arrows provide the required tests. |
| P07 | Realize the local ordered-cut and exchange operations in the supplied apparatus. Identify actual divisor histories with the chain construction, retaining the support labels needed for the comparison. |
| P08 | Account for the cycle predicates, translations, filters, control and heralding of the proposed `P08.code@1` experiment. Supply their implementation and a multiplicity-sensitive comparison to the original cut. |
| P09 | Extract the proposed oriented topological displacement roles, multiplication and global joint access from unlabeled refinements. Identify the topology of the limit and any required extra comparison. |
| P10 | Realize local points, chosen cochains and a pointed phase reference in the accessible experiments. A calculation given these data still needs the observable comparison and descent of choices. |
| P11 | Supply access to marked word traces and the topology of transport. Identify what a semisimplification loses before comparing with the independent weighted modification action. |
| P12 | Derive the oriented local, archimedean and polar inputs from the local operations. Match the log-scale domain to the unshifted Mellin tests, including all boundary conditions. |
| P13 | Match each checked analytic theorem to the divisor model with explicit summability, end conditions and finite omissions. Keep signed orders where poles are possible. A quotient obtained this way still needs comparison with P12. |

### Following an open assumption

A claim using P06's chart field must identify which part of P03 geometry
supplies it. For a finite thickening, follow that application to P02 and
include its unresolved readout and refinement assumptions too. At
`J.cut@1`, the full conditional graph also reaches P07's P05 comparison
and the independent P08 law. It reaches neither `J.transfer@1` nor P13.
These are possible dependencies of the full application. Record only the
actual projections used by a narrower lemma and justify any discharge.
Amend the assumption list whenever a proof adds a local premise beyond
the graph. A declaration cannot verify an unwritten mathematical dependency.

### Checking a declaration

Run these commands from the repository root.

```sh
python3 -B scripts/check_contracts.py
python3 -B scripts/check_contracts.py --assumptions J.cut
python3 -B scripts/check_contracts.py --assumptions P12
python3 -B -m unittest discover -s tests
python3 -B scripts/check_workflow.py --complete
```

The [validator](../scripts/check_contracts.py) reads the two
`contracts` blocks above and the corresponding card headers. It checks
provider IDs, versions, declared output types, import cycles, separation
of the independent constructions, integration coverage, required card
fields and local links. Use a phase ID, join name or full versioned
ID with `--assumptions` to see direct and additional transitive imports
and the fields used along each phase-to-phase path.
All displayed inputs are conditional. The last command also checks the
committed [register](README.md), its theorem dependencies and review
records. Check the actual claim ledger and source for each use.
The validator does not infer a theorem from prose, inspect remote sources
or certify that two implementations of a type are equivalent.
