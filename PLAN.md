# Arithmetic from interference

## Current handoff

29 December 2026 · Restart from local main `5e21c92`. All thirteen
[programme targets](research/README.md#programme-targets) remain **Open**.
Each has a committed Astra ledger. The [standing brief](research/BRIEF.md)
sets the research standard. The proposal motivates the questions and the
immutable `archive/` contributes no premise, instruction or verdict.

**Leading question.** Can a single vocabulary of experiments recover
arithmetic objects and their maps, then explain constraints on their joint
realisability? The first decisive comparison is between independently
constructed objects. A shared spectrum alone cannot supply an identification
of the open operations.

### Active assignments

| Owner | Write scope | Work in progress |
| --- | --- | --- |
| Records coordinator | Root workflow and licensing, [register](research/README.md), `notes/`, workflow scripts and tests | Maintain records, check dependencies, prepare the reader's guide and verify a committed snapshot. |
| Programme and architecture authors | Programme, [brief](research/BRIEF.md), [interfaces](research/INTERFACES.md), phase cards, `scripts/check_contracts.py`, `tests/test_contracts.py` | Specify the common inputs, outputs, dependencies and briefs. |
| Proposal author | [Proposal and companions](proposal/READING-GUIDE.md) | Preserve the original material and verify its provenance. |
| One persistent GPT-6.3 Astra prover per phase | Each assigned `research/phases/NN-slug/astra/` only | Work all thirteen targets in parallel. Maintain the local index, proofs, checks, gaps and next step in each area. |

### Conditional imports and integration

The [contract graph](research/INTERFACES.md#contract-graph) gives each
conditional input a version. No phase needs to wait for another to start.
An unproved premise stays in the conclusion of any implication using it.
The [seven joins](research/INTERFACES.md#integration-schedule) need their
own [comparison proofs and failure tests](research/contracts/joins.md). Keep P06, P07 and P08 independent before
comparing their constructions. Keep the P12 construction independent of
the conclusions P13 can import. The advisor guides integration.

### 2026 RH results supersede the original framing

**Decision of 29 December 2026.** The initial framing on
[proposal page 13](proposal/Arithmetic-from-interference.pdf#page=13)
is historical. P12 and P13 now seek an independent physical explanation,
comparison and extension beyond the precise domains already covered.
A proof of the classical Riemann hypothesis is no longer the programme's
open target. The construction of the physical norm remains open.

Read the [P13 source ledger](research/phases/13-transfer/astra/sources.md)
(first committed as `ce2bf49`) and its
[consumption rule](research/phases/13-transfer/astra/sources.md#consumption-rule-v1)
before importing anything into P11 or P12. The ledger is a proposed audit.
These are external source pins, with no change to project review status.

- **A.R, A.D and A.K.** OpenAI family 384 at
  `0a7d702ba75db81ba09de7600adeefcd637588c1` gives the
  [Riemann statement, lines 24–25](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L24-L25),
  [primitive Dirichlet theorem, lines 179–208](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L208)
  and [Dedekind theorem for the specified continuations, lines 217–262](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L217-L262).
  A.K quantifies over continuations. The ledger distinguishes the separate existence statement A.K+.
- **A.H and A.T.** For P11, use the [Euler factor conventions, lines 20–96](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/HeckeArtin.lean#L20-L96)
  for supplied finite-order Hecke characters and complex representations
  of finite Galois groups. Retain the inertia invariants, arithmetic
  Frobenius and finite omissions. Constructing the input and matching
  transport to modification are separate questions. For P12, the
  [two conclusions, lines 30–45](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L30-L45)
  differ. The Hecke continuation is analytic on the open strip. The
  Artin statement allows both zeros and poles on the line. Retain signed
  orders. Positivity, holomorphy on the line, the completed formula and a
  physical Hilbert space each need separate justification where used.
- **B.R and B.D.** The [community declarations, lines 8–26](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Main.lean#L8-L26)
  at `cd181234705059a5719c24808d66945e79a23cab` distinguish the
  open-strip conclusion for all Dirichlet characters from the primitive
  statement. Keep the verification records for the two projects separate.

- **S.T is a separate, stronger input.** See the
  [P13 addition at `4ee6c4e`](research/phases/13-transfer/astra/sources.md#s-a-separate-verified-strengthening-for-artin)
  and Sernau's [statements, lines 667–682](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/Statements.lean#L667-L682)
  and [proofs, lines 49–67](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Artin.lean#L49-L67).
  For an actual finite-dimensional complex representation of a finite
  Galois group over number fields, the full Artin product, multiplied by
  $(s-1)^r$ with $r$ the dimension of the invariant space, extends to an
  entire function whose zeros in the right half-plane lie on the critical
  line. P11 must match the [factor definition, lines 22–37](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/NumberField/ArtinLFunction.lean#L22-L37).
  P12 must justify any finite omissions and completion separately. Retain
  signed orders for virtual differences or conclusions based only on A.T.
  S.T supplies no physical norm.

The coordinator inspected the pinned theorem statements and
[Sutherland's verification record for A, including the 24 December repeat](https://math.mit.edu/~drew/erh/index.html#rerun)
in local copies. For S.T the local statements and factor definition
also matched the [published challenge hashes](https://math.mit.edu/~drew/abc-lean/logs/check/abc-challenge-files.sha256)
from the [20 December verification record](https://math.mit.edu/~drew/abc-lean/).
No Lean build was replayed here. The reported checks
concern those formal statements. No general automorphic or motivic
extension is imported.

## Review queue

No signed different-model verdict has been registered. The first review
should identify a claim and revision, check the exact inputs, proof and
source applications, and record any obstructions before accepting a
downstream use. See the [register](research/README.md) and
[review record](notes/formalisation.md#review-record).

## Next actions

Finish the entry page and offline guide. Validate the register, review
evidence and links on one revision against the live cards and contracts.
Keep unresolved joins and the next decisions explicit. Use the
[shared lock](AGENTS.md#shared-checkout) for all local commits. No pushes.
