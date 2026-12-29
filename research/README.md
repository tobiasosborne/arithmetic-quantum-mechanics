# Research register

**All thirteen programme targets are Open.** This is the authoritative
record of mathematical status. The [handoff](../PLAN.md#current-handoff)
sets priorities and the [standing brief](BRIEF.md) explains how to work.
The [proposal](../proposal/Arithmetic-from-interference.pdf) supplies
questions and exploratory evidence. No inherited result has standing here.

## Programme targets

**Admitted theorem dependencies · none.** The conditional imports below
are **hypotheses for applications**. Read the
[versioned contract graph](INTERFACES.md#contract-graph) for their input
and output types. A dash means the phase declares no upstream programme
port. Every phase can start independently. A matching port name proves
nothing about existence, identification or compatibility.

The [seven integration joins](INTERFACES.md#integration-schedule) are open
comparisons. They connect space, physics, cuts, transport, the norm,
transfer and the whole programme. The [comparison requirements](contracts/joins.md) specify the maps,
normalisations, failure tests and assumptions on both sides. Before
using a draft, check the [opening differences](INTERFACES.md#opening-adapters).

Each card states the problem. Its linked Astra ledger is the local index of
claims, proofs, references, failed approaches and unresolved joins.

| ID | Claim or target | Scope and supplied inputs | Conditional imports | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| P01 | Characterise operational laws and recover spaces and maps. | A fixed language of anonymous experiments, allowed comparisons and refinements. Specify the image and ambiguity. | — | Open | [card](phases/01-foundations/README.md) · [ledger](phases/01-foundations/astra/README.md) |
| P02 | Recognise finite rings and reconstruct their arrows. | All finite commutative rings in scope, including mixed characteristic and nilpotents. Track the weights of physical implementations. | — | Open | [card](phases/02-rings/README.md) · [ledger](phases/02-rings/astra/README.md) |
| P03 | Recover geometry, covers and changes of presentation. | Anonymous comparison data with the precise markings and equivalences stated. Identify any lost twists or descent data. | `P02.rings@1` | Open | [card](phases/03-geometry/README.md) · [ledger](phases/03-geometry/astra/README.md) |
| P04 | Derive physical predictions and their resource costs. | Constrain locality, access, precision and control. Verify coherence separately from indistinguishability of separate preparations. | `P02.rings@1`, `P03.geometry@1`, `P05.absolute@1` | Open | [card](phases/04-physics/README.md) · [ledger](phases/04-physics/astra/README.md) |
| P05 | Characterise operations before the coefficient field is chosen. | Vary the register and comparison rules. Justify naturality, positive processes, control and base change. | — | Open | [card](phases/05-absolute/README.md) · [ledger](phases/05-absolute/astra/README.md) |
| P06 | Construct primitive sectors and their correspondences. | Open comparisons for curves and families. Recover multiplicities, Frobenius, duality and composition without supplied point counts. | `P03.geometry@1` | Open | [card](phases/06-motives/README.md) · [ledger](phases/06-motives/astra/README.md) |
| P07 | Explain graded traces by a local construction. | Open histories with updates and gluing. Derive signs, cancellations and surviving modes compatibly with maps. | `P05.absolute@1` | Open | [card](phases/07-graded/README.md) · [ledger](phases/07-graded/astra/README.md) |
| P08 | Derive a positive primitive pairing and explain purity. | Recover the geometric pairing, weights and repeated modes from the physical comparison rules independently of the desired inequality. | — | Open | [card](phases/08-purity/README.md) · [ledger](phases/08-purity/astra/README.md) |
| P09 | Recover places and global arithmetic from joint laws. | Compatible local towers, archimedean domains and cross-place comparisons. Account for the global diagonal. | `P02.rings@1` | Open | [card](phases/09-adelic/README.md) · [ledger](phases/09-adelic/astra/README.md) |
| P10 | Detect and classify failures of global realisability. | Local preparations, refinements and overlap maps. Derive obstruction data and specify which conclusions are sufficient. | `P09.adelic@1` | Open | [card](phases/10-descent/README.md) · [ledger](phases/10-descent/astra/README.md) |
| P11 | Match transport and modification on linked probes. | Independent constructions with fusion, levels, stabilisers, adjoints and ramification. Track their common sectors. | `P03.geometry@1`, `P09.adelic@1` | Open | [card](phases/11-reciprocity/README.md) · [ledger](phases/11-reciprocity/astra/README.md) |
| P12 | Explain analytic positivity through open experiments. | Specify the test space, local distributions, signs, domains and regulator limits. Distinguish imported results from the construction. | `P09.adelic@1`, `P11.reciprocity@1` | Open | [card](phases/12-analytic/README.md) · [ledger](phases/12-analytic/astra/README.md) |
| P13 | Transfer the mechanism to further arithmetic families. | Specify the completed functions, poles, multiplicities, local inputs and exact hypotheses for each extension. | — | Open | [card](phases/13-transfer/README.md) · [ledger](phases/13-transfer/astra/README.md) |

## Claim status and dependencies

- **Open** records a goal or missing implication. A programme target stays
  open while any part of its stated scope is missing.
- **Proposed** records an argument awaiting independent review. This is the
  highest standing a local draft can have on its own. A proposed proof may
  still contain explicit gaps. Read its ledger before reuse.
- **Reviewed** requires a [signed acceptance](../notes/formalisation.md#review-record)
  from a different model for the exact revision and scope. Even a reviewed
  conditional implication leaves its hypotheses to be established.

Each positive decimal local ID, such as `P01.1`, belongs to the corresponding
ledger. Provers maintain these indexes in their own areas. The records
coordinator alone enters individual claims here when needed for integration
or review. A local statement absent from this table is at most Proposed.
Source reports and diagnostics stay distinct from proof status.

## Integrated claims

No individual claim has been accepted. The [review queue](../PLAN.md#review-queue)
tracks what needs checking. For individual claims use the following columns instead.
Give the exact conclusion, scope and retained hypotheses. List internal
claims actually used as theorems under **Depends on**, separated by commas,
or write `none`. Every such dependency must have its own row. A Reviewed
entry can depend as a theorem only on Reviewed entries. Record an unproved
premise under **Scope and supplied inputs** and give its local ID there.

Link the study using `[proof](phases/NN-slug/astra/file.md#heading)` and
the signed report using `[review](phases/NN-slug/reviews/file.md)`. Keep
external locators with the proof. If an input changes, revisit the dependent
rows and the handoff. Preserve the original finding, repair and recheck in
the review history.

| ID | Claim | Scope and supplied inputs | Depends on | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
