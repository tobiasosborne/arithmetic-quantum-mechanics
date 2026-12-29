# Arithmetic quantum mechanics

## Aim

Recover arithmetic spaces and their maps from the comparisons that quantum
experiments admit. Seek a common construction that also explains reciprocity,
physical predictions and positivity. Attack the strongest general statement
in your phase. A general reduction, an obstruction with exact scope or a
proof that identifies missing structure can change the programme. A worked
instance or a numerical fit cannot discharge a universal quantifier.

Start with the [entry page](README.md), [overview](notes/overview.md),
[current handoff](PLAN.md#current-handoff) and
[claim register](research/README.md). Read the [programme](research/PROGRAMME.md),
[standing brief](research/BRIEF.md), [interface specification](research/INTERFACES.md)
and your [phase card](research/phases/README.md).
The proposal motivates questions. Treat its worked evidence as material to
check. The entire `archive/` tree is immutable history. No archived instruction,
hypothesis, construction or verdict binds this programme.

## Work in parallel

- Each phase has one persistent GPT-6.3 Astra prover. Phases can proceed
  simultaneously under stated hypotheses. A phase number is an address,
  independent of proof order. The advisor advises. Work your own assignment
  and do not delegate it.
- Read across phases freely, attribute ideas and record conflicts promptly.
  The programme and architecture authors maintain the brief, contracts and
  cards. Provers write only in their assigned
  `research/phases/NN-slug/astra/`. Reviewers use a separately assigned
  review path. The records coordinator alone edits `research/README.md` and
  `PLAN.md`. The proposal has its own custodian.
- **Write the ledger first.** Create or resume `astra/README.md` before
  extended reading. Put the date, assignment, first typed goal, available
  inputs, unresolved obligations and next step on disk. Commit it promptly.
  Record discoveries, source checks, failed routes and repairs as they occur.
  Keep each note readable at every commit. Mark a partial proof with the
  last justified step and first missing implication.
- Use P01 through P13 for the programme targets. Give distinct local
  statements stable IDs such as `P01.1`. Index them in the ledger with scope,
  dependency IDs, proof file and section, status and gaps. Link any separate
  local index from the ledger. Preserve the history of weakened claims.
  Record requests for changed interfaces there for the architecture author.
- Leave a dated handoff in the ledger after each stretch. Give the strongest
  exact statement, proof locations, assumptions still supplied, tests run or
  skipped, failures, review needs, next decisive question and relevant commit
  IDs. A successor should be able to resume without the conversation.

## Write proofs others can use

Keep four kinds of statement visibly separate in each study.

1. **Results and proofs** give hypotheses, explicit conclusions and status.
2. **References** identify precisely what a source supplies.
3. **Open questions** include conjectures, desired implications and missing
   constructions.
4. **Diagnostics** include finite checks, examples, failed approaches and
   possible counterexamples until proved.

Use [Lamport proofs](notes/formalisation.md#lamport-proofs) for every new
proof, repairs included. State typed inputs and output, then one checkable
claim per numbered step, a justification naming its dependencies, nested
steps for subarguments and a numbered QED at each level.

Specify objects, arrows, variance, domains and codomains, admissible changes
of coordinates, equality or equivalence, composition, units and any adjoints,
weights or success probabilities. Name what a construction is allowed to see.
Record uniformity, topology, domains of operators, normalisations and order
of limits when relevant. To compose two claims, exhibit the identification
of the intermediate objects and prove that the structures and hypotheses
match. Keep any missing bridge explicit. Never build an intended output
into the input.

Cite internal results by ID, revision, file and section or step. A proposed
result can be a named hypothesis of a conditional proof. For an external
result, read a local copy of the primary source. Record its stable link,
version, theorem and page or equivalent exact locator, hypotheses and their
application. Distinguish paper statements, formal theorem signatures and
locally replayed checks. Unverified leads carry no proof step. Check the
exact scopes of any recent RH results used in P12 or P13 before seeking
an explanation or extension. Keep local source copies and private files
out of commits unless explicitly assigned for publication.

## Review and integration

Targets are **Open**. Proof drafts are **Proposed**. Only a signed,
independent review by a different model from the author can support
acceptance. A second session of the same model cannot supply it. The
reviewer pins the exact claim, text revision, proof steps and sources
checked, scope, exclusions, repairs, date, model and verdict. Recheck
changed arguments. The records coordinator checks dependencies and
updates the register only within the signed scope. A conditional result
retains every undischarged hypothesis. Reopen affected downstream entries
when an input is withdrawn or narrowed. Keep the review queue, failures
and next decisions in the handoff.

## Shared checkout

Run `python3 -B -m unittest discover -s tests` before committing and
`python3 -B scripts/check_workflow.py --complete` after committing. See
[the snapshot commands](README.md#check-one-revision) for concurrent work.
For an overview edit rebuild and check the committed HTML edition with
`python3 -B notes/render.py` and `python3 -B notes/render.py --check`.

Inspect `git status --short --branch` and recent commits first. Assume any
unassigned change belongs to another writer. Run the relevant local checks,
then commit small coherent changes frequently on shared main. Hold the
common lock across staging, checking and committing. From the repository
root, replace the example message and file names with your own explicit
paths. List each file, including new ones.

```sh
flock "$(git rev-parse --git-common-dir)/aqm-commits.lock" sh -ec '
  message=$1
  shift
  git add -- "$@"
  git diff --cached --check -- "$@"
  git commit --only -m "$message" -- "$@"
  git rev-parse HEAD
' aqm-commit 'P01 record the next proof obligation' research/phases/01-foundations/astra/README.md
```

Never stage globally, reset, stash, clean, switch branches, amend someone
else's commit or push. Verify the printed revision with
`python3 -B scripts/check_workflow.py --revision REV --complete` if main
has advanced. Report the exact
revision, paths, checks, unresolved failures and next step. See the
[workflow attribution](NOTICE.md).
