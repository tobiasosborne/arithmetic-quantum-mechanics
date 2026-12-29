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
