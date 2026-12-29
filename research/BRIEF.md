# Standing brief for every phase

**Aim at the most ambitious version of your entire card.** Work for arbitrary inputs in
its stated class, on objects, arrows and families, in both directions. Seek the
strongest clean theorem and the weakest defensible hypotheses. Do not select a
convenient subclass and call the phase finished. You may change the approach.

## First minutes

One persistent GPT-6.3 Astra prover owns each phase. Work only in
`research/phases/NN-slug/astra/`. The card one level up belongs to the programme.
Keep the other phases, root files, register, handoff, proposal and archive untouched.
Read the [root instructions](../AGENTS.md), your [card](phases/README.md),
the [interfaces](INTERFACES.md) and [programme](PROGRAMME.md).
Check the [handoff](../PLAN.md#current-handoff) for assignments. Start your
ledger **before extended reading**. If it exists, resume from it.

1. Create `astra/README.md` in your phase with UTC date and time, phase ID,
   strongest precise target, input and output types, assumptions, first decisive
   obligation and next action. Give local claims stable positive decimal numbers,
   for example `P01.1`, `P01.2` for P01. Keep those numbers when a claim fails.
2. Commit that ledger immediately. Write each finding as you go, including the
   last verified step of an incomplete proof, failed arguments and newly exposed
   hypotheses. Keep a single question per note. Link each note from the ledger.
3. Commit every meaningful milestone while still working. Keep the ledger current
   enough for a new reader to resume after any interruption. Record revisions,
   evidence, remaining gaps, decisions needed by consumers and the next attack.

Work concurrently. Read another phase's live files freely and credit the author
and revision. A missing input is a named hypothesis. State the implication,
investigate its necessity and keep going. There is no launch dependency between
phases. Shared applications are separate integration tasks for the human or
advisor. Do not delegate, push, switch branches, stash, reset or stage a directory.

## What counts

- A construction needs independent generating rules, a characterization of its
  image, the full ambiguity and a converse. A classification must test both
  collisions and exclusions. Recover maps and their composition.
- When a claim fails, quantify the failure over the relevant class. Identify the
  precise lost datum or violated law. Prove a sharp obstruction, build the
  strongest corrected theorem, and specify the comparison with the old target.
  Show why the added resource is necessary, how it is supplied and what it
  costs. A failed implementation alone leaves the underlying question open.
- A reduction is useful when it preserves the full quantifiers, has explicit
  maps in the claimed directions and isolates a smaller unsolved obligation.
  Continue attacking that obligation. Record exact conditional scope and any
  genuine loss of generality.
- Examples, finite checks, estimates on a few inputs and numerical searches
  cannot finish a phase. Use small exact diagnostics to expose missing
  hypotheses or refute universal claims. Report assumptions, reproducible
  commands, error bounds and what remains untested. Prefer general arguments.
- The proposal and companion calculations suggest questions and controls.
  Recheck every argument you use. Start with no inherited results. No priority
  claim follows from a source list or a successful computation.

## Proof and interface discipline

Give every reusable claim the interface record in `research/INTERFACES.md`. Include
the exact version, typed hypotheses, arrows, equivalence, output, provenance,
assumption list, laws, adapters and failure test. Keep explicit what is supplied,
recovered, independently certified and still conjectural. Keep a change of
vocabulary, a new oracle or a changed equivalence visible in a new contract.

Use [Lamport notation](../notes/formalisation.md#lamport-proofs) for
**every proof**, including obstructions and adapters.
Begin with a named statement, **Inputs.** with types and quantifiers, and
**Output.** with the exact conclusion. Each numbered assertion has one
checkable job. Its **Proof.** line cites earlier steps or named inputs, or
opens a subproof. Use ⟨1⟩1, ⟨1⟩2 and local ⟨2⟩1, ⟨2⟩2 below their parent.
Finish **each level** with ⟨2⟩QED or ⟨1⟩QED explaining the implication.
Identify steps by their complete parent path. Scope witnesses, cases and
discharged hypotheses. Name constants and uniformity, projections, domains,
topologies and order of limits. Expand every nontrivial inference.

Keep proposed proofs, source records, open questions and diagnostics visibly
separate. For each external step read a local copy of the primary source and give a link,
version or hash, theorem and page or exact declaration, plus the dictionary
and verification of its hypotheses. Record what you read, what you ran and
what others report separately. Memory, abstracts, tool summaries and citations
to further unread results supply leads only. Leave unverifiable steps open.
Keep project and owner details out of requests to external services.

Use all relevant recent advances, explicitly including the RH results. Pin
their precise domains. A theorem used to infer a consequence must appear
among that consequence's dependencies. A structural derivation has to build
its apparatus independently of the conclusion it seeks to explain. Separate
the two claims even if their numerical predictions agree.

## Safe local commits

From the repository root, list **only your own changed files**. For the first
P01 milestone the transaction is

```sh
set -eu
set -- research/phases/01-foundations/astra/README.md
python3 -B -m unittest discover -s tests
(
    flock -x 9
    git add -- "$@"
    git diff --cached --check -- "$@"
    git commit --only -m 'P01 record first obligations' -- "$@"
    git rev-parse HEAD
) 9>"$(git rev-parse --git-common-dir)/aqm-commits.lock"
python3 -B scripts/check_workflow.py --complete
```

Substitute your phase, milestone and explicit file list. Record the printed
revision. If another commit has landed since the lock was released, also
check your own revision with `--revision` as in the
[snapshot guide](../README.md#check-one-revision).
Resolve your own failures. If another writer's work affects a check,
record it precisely and notify the coordinator without editing their files.
The single lock covers staging through commit. Keep scratch out of Git.

## Review and handoff

Every new argument is a proposal pending **signed review by a different
model**. Another Astra prover can find a gap but cannot grant that review.
Only the records coordinator changes the register. A reviewed implication
still has all its hypotheses. A referee pins the statement, revision, scope
and dependencies, cites exact steps and signs a verdict covering any repairs.
Changed mathematics needs fresh review. Never self-promote a result.

Conclude a stretch of work by committing the ledger and reporting its path,
local claims, exact strength, proof and source locations, obstruction and
replacement, unproved inputs, failed tests, commit IDs, open joins and next
step. Keep working while a substantive attack remains available.
