# Arithmetic from interference

## Current handoff

29 December 2026 · Restart from local main `5e21c92`. All thirteen
[programme targets](research/README.md#programme-targets) remain **Open**.
Each has a committed [Astra ledger](research/phases/README.md).
The [programme](research/PROGRAMME.md) gives the full goal and the
[standing brief](research/BRIEF.md) sets the research standard. The proposal motivates the questions and the
immutable `archive/` contributes no premise, instruction or verdict.

**Leading question.** Can a single vocabulary of experiments recover
arithmetic objects and their maps, then explain constraints on their joint
realisability? The first decisive comparison is between independently
constructed objects. A shared spectrum alone cannot supply an identification
of the open operations.

### Active assignments

| Owner | Write scope | Work in progress |
| --- | --- | --- |
| Records coordinator | Root workflow and licensing, [register](research/README.md), `notes/`, workflow scripts and tests | Keep the [guide](notes/overview.md), register, review evidence and links consistent at each handoff. |
| Programme and architecture authors | Programme, [brief](research/BRIEF.md), [interfaces](research/INTERFACES.md), phase cards, `scripts/check_contracts.py`, `tests/test_contracts.py` | Maintain the declarations, fields, comparison tests and phase scopes. |
| Proposal author | [Proposal and companions](proposal/README.md) | Preserve the release and its provenance separately from the active studies. |
| One persistent GPT-6.3 Astra prover per phase | Each assigned `research/phases/NN-slug/astra/` only | Work all thirteen targets in parallel. Maintain the local index, proofs, checks, gaps and next step in each area. |

### Conditional imports and integration

The [contract graph](research/INTERFACES.md#contract-graph) gives each
conditional input a version. No phase needs to wait for another to start.
An unproved premise stays in the conclusion of any implication using it.
The [seven joins](research/INTERFACES.md#integration-schedule) need their
own [comparison proofs and failure tests](research/contracts/joins.md).
Read the [twelve required input fields](research/INTERFACES.md#what-each-consumer-actually-needs)
and [opening differences](research/INTERFACES.md#opening-adapters) before
substitution. Keep P06, P07 and P08 independent before comparing their
constructions. Keep the P12 construction independent of
the conclusions P13 can import. The advisor guides integration.

### Phase checkpoint

At `ea76380856695a6ae1bb64418c92d1e6637d82b1`, 17:03 UTC on 29 December,
the ledgers reported the following work. **Every draft is provisional.**
The short revisions pin the ledger entries. The links open the live files,
where the next steps may already have moved on. These questions record
what remained at this checkpoint, without setting a limit on ambition.

| Ledger | Last ledger edit | Draft in scope | Next question at this checkpoint |
| --- | --- | --- | --- |
| [P01](research/phases/01-foundations/astra/README.md) | `6c5a3e0` | Positive atlas recognition with supplied incidence and local devices | Which directed comparisons descend, and what access do displacement controls require? |
| [P02](research/phases/02-rings/astra/README.md) | `9229e75` | Record channels and a consistency test on diagrams | What memory and frame choices suffice for common recovery across sections? |
| [P03](research/phases/03-geometry/astra/README.md) | `b8a9a0a` | Effective tests for supplied geometric witnesses | How does arbitrary local transport relate to finite comparisons and their physical implementation? |
| [P04](research/phases/04-physics/astra/README.md) | `5b2b203` | Linked observations for diagrams of invertible Boolean packets | Can the fixed counts predict a withheld observable under the allowed operations? |
| [P05](research/phases/05-absolute/astra/README.md) | `24c4b59` | Three-copy Bell protocol with specified control and preparation | How do predictions change when comparisons include all channels? |
| [P06](research/phases/06-motives/astra/README.md) | `8653fff` | Local signed readout and leading intersection | What is the kernel on open experiments, and how do tensor products, duals and extensions act? |
| [P07](research/phases/07-graded/astra/README.md) | `847f0a0` | Coherence for separated degrees and a proposed extra input of pointed neighbourhoods | Can the additional access be realised and costed before any trace comparison? |
| [P08](research/phases/08-purity/astra/README.md) | `212982a` | Finite spans with scheme lengths for curves | Does composition descend to the null quotient with spectators, retaining the intended ranks? |
| [P09](research/phases/09-adelic/astra/README.md) | `ad6e86e` | Completion under a rational subfield hypothesis | Can an additive lattice force common dimension and the required integral structure? |
| [P10](research/phases/10-descent/astra/README.md) | `67046af` | Surface obstruction and finite cochain diagnostics | Which simultaneous witnesses and noncommuting probes admit operational recognition? |
| [P11](research/phases/11-reciprocity/astra/README.md) | `dad047c` | Unramified covers and an audit of geometric hypotheses | Are the four Lie conditions available, and which actions still need identification? |
| [P12](research/phases/12-analytic/astra/README.md) | `88f0156` | Local functional, reflected pairing and marked dynamics | Can local data justify the gluing and remove the reflection independently? |
| [P13](research/phases/13-transfer/astra/README.md) | `427e27d` | Divisor criterion, Mellin tests and local Euler factors | What controls each multiplicity block under error, and which completion statements still need a bridge? |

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
- **C.D is the all-character input of P13.4.** For the readable edition at
  `72fead102f663d5c7a407964a13dc0cf9d977207`, see the
  [Dirichlet predicates, lines 6–16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L6-L16),
  [proof entries, lines 13–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L13-L22)
  and [external verification, including the 24 December repeat](https://math.mit.edu/~drew/shortgrh/#rerun).
  The open-strip assertion covers every Dirichlet character of nonzero
  modulus. It gives no location claim on the left boundary for an
  imprimitive character. Keep the exception at one for the trivial
  character in the separate right-half-plane statement.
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

There is no signed acceptance. The [five indexed proposals](research/README.md#integrated-claims)
locate the first comparisons. A reviewer using a different model must pin
the precise revisions and [sign each verdict](notes/formalisation.md#review-record).
The register controls status. A ledger report or successful command alone
changes none of it.

1. For **P12.1** check the local terms, real place, cutoff estimates and
   boundary hypotheses. For **P13.1–2** check the visible subspaces,
   summability and vanishing conditions before using them in **P13.3**.
2. Compare **P12.1** with **P13.3** on the
   [same centred tests](research/contracts/joins.md#jtransfer1).
   Check signs, both endpoints, the three integration measures and the full
   polarised identity. Equality of scalar readings leaves the multiplicity
   comparison open. A transferred positivity argument cannot establish the
   independent construction.
3. For **P13.4** check the arithmetic Frobenius convention, inertia
   invariants and finite omissions against A.T and S.T separately. The
   [P12 source notes](research/phases/12-analytic/astra/sources.md) give
   further leads with their own hypotheses. Require separate checks for
   completed formulas and wider families.
4. For the other joins start with the
   [comparison tests](research/contracts/joins.md) and each phase's
   current ledger. Record the first incompatible input, failed argument,
   proposed repair, lost scope and next test. Keep changed proofs in the
   queue until the repair itself has a verdict.

## Operational handoff

**Verified on 29 December 2026 at 17:05 UTC.** A clean export of
`b38499c4f3c2d99934645d93fffb3902174b3937` passed 27 tests, all thirteen
cards, seven joins, the registered dependency and link checks, and an exact
rebuild of the [offline overview](notes/overview.html) with `fmd 0.4.2`.
The supplementary print layout check returned two pages without findings.
The Git check confirmed the archive tree at `5e21c92` was unchanged.
All thirteen ledger pins and five proposal pins matched the checkpoint.
These checks validate records. They confer no mathematical status.

The [entry page](README.md) gives the [snapshot commands](README.md#check-one-revision).
The shared work continues on local main. Use the
[common lock](AGENTS.md#shared-checkout) with explicit files and retain
the revision printed inside the lock. Never push from this assignment.

A P01 check at `c1dcfc9` once read newer requirements for fields added
later. Since `0c41c3f`, the committed check runs the contract checker in
the selected Git export. The earlier revision now passes. A directory
snapshot uses the invoking checker and has no Git history check.

At the next handoff refresh the checkpoint, preserve outstanding review
pins, and revisit every dependent row if a statement or source changes.
Do not infer closure from the number of drafts or from green tests.
