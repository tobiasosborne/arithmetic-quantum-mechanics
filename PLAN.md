# Arithmetic from interference

## Current handoff

29 December 2026 · Restart from local main `5e21c92`. Targets P01 through P13
are **Open**. No proof, assumption or review carries over from the immutable
`archive/`. The programme asks what arithmetic can be recovered from
interference, which additional inputs are necessary and how far the resulting
comparisons extend.

### Active assignments

| Owner | Write scope | Work in progress |
| --- | --- | --- |
| Records coordinator | Root workflow and licensing, `research/README.md`, `notes/`, workflow scripts and tests | Establish the claim register, reader's guide, validation and review process. |
| Programme and architecture authors | `research/PROGRAMME.md`, `research/BRIEF.md`, `research/INTERFACES.md`, phase cards, `scripts/check_contracts.py`, `tests/test_contracts.py` | Specify the common inputs, outputs, dependencies and phase briefs. |
| Proposal author | `proposal/` | Preserve the programme proposal and its provenance. |
| Phase provers | Each assigned `research/phases/NN-slug/astra/` only | Start with a dated local `README.md` ledger. State the target, imports, first proof obligation and next step. |

### Next actions

1. Index the thirteen open targets in `research/README.md`. Keep proposed claims
   and their proofs in the corresponding phase. Only the records coordinator
   changes the register or this handoff.
2. Check each interface against the live phase cards. Record missing inputs as
   obligations. No claim has a signed independent review yet.
3. Validate a committed snapshot and leave the commands, remaining gaps and next
   decisions here. Commit explicit owned paths under the common Git lock.
   No pushes.

## Review queue

No signed different-model verdict has been registered. The first review
should identify a claim and revision, check the exact inputs, proof and
source applications, and record any obstructions before accepting a
downstream use. See the [register](research/README.md) and
[review record](notes/formalisation.md#review-record).
