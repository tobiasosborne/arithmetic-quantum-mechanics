# Arithmetic quantum mechanics

**How much arithmetic can a laboratory recover by comparing quantum systems?**
Give observers the ability to exchange copies, combine experiments and read
interference. Erase the arithmetic labels. Can the observers recover the space,
its maps and the ambiguity in that answer? In return, can the recovered
arithmetic predict a correlation or forbid a physical operation?

[Read the overview](notes/overview.md) · [Offline edition](notes/overview.html) ·
[Programme](research/PROGRAMME.md) · [Register](research/README.md) ·
[Current handoff](PLAN.md#current-handoff)

## Where to start

The [thirteen phase cards and ledgers](research/phases/README.md) describe
parallel approaches. **All thirteen targets are open.** Work in the ledgers
is provisional. The [research register](research/README.md#programme-targets)
gives the scope of each target and the conditional inputs each phase may use.
A result enters as reviewed only after a different model signs a verdict
on its exact statement and proof revision.

- **Spaces and operations, P01–P05.** Seek an intrinsic test for which
  laboratory laws come from arithmetic. Recover all maps and explain the
  physical cost of implementing them. Determine which operations survive
  a change of coefficients.
- **Open experiments, P06–P08.** Construct the primitive response space,
  the graded operations and a positive pairing independently. Test their
  agreement on maps, adjoints and multiplicities before closing the wires.
- **Local and global data, P09–P11.** Recover a global field from comparisons
  across places, detect obstructions to gluing local preparations and match
  transport with modification on linked probes.
- **Analytic comparison, P12–P13.** Construct a norm from local operations.
  Separately, establish what follows from the [precise 2026 source statements](PLAN.md#2026-rh-results-supersede-the-original-framing).
  The aim is explanation and extension. The [current objective](research/PROGRAMME.md#current-analytic-objective)
  supersedes the original framing of the Riemann hypothesis.

The [interfaces](research/INTERFACES.md#contract-graph) specify typed
hypotheses and the [seven joins](research/INTERFACES.md#integration-schedule)
identify the comparisons that still need proofs. For motivation see the
[original proposal and experiments](proposal/README.md). Their calculations
are exploratory. The immutable `archive/` holds the previous notebook.
This programme starts without inherited mathematical results.

## Working here

Read the [contribution rules](AGENTS.md), [standing brief](research/BRIEF.md)
and [worked Lamport proof](notes/formalisation.md#lamport-proofs).
Start with your assigned ledger, make source checks reproducible and commit
small changes to explicit owned files under the [shared lock](AGENTS.md#shared-checkout).
The records coordinator maintains the handoff and register.

## Check one revision

Use Python 3.12 with the standard library and Git. Local commits also use
`flock`. No Python packages are needed for these workflow checks. From the
repository root run

```sh
python3 -B scripts/check_workflow.py --complete --index
python3 -B -m unittest discover -s tests
```

[The workflow check](scripts/check_workflow.py) exports one local commit
(default `HEAD`). It verifies the immutable archive tree ID, target and
theorem tables, conditional imports, review records, internal links and
offline edition. `--index` lists the local IDs mentioned by each ledger.
It cannot distinguish a proposed proof from a gap or verify a signature.
The [contract checker](scripts/check_contracts.py) also checks the thirteen
typed exports and seven joins. Inspect the assumptions of a single target
with `python3 -B scripts/check_contracts.py --assumptions P12`.

Use `--revision REV` to pin a trusted commit. The contract check runs
the script from that export so later contract requirements cannot invalidate
an earlier declaration. For an exported directory use `--snapshot DIR`.
It runs the invoking checkout's checks on those records without executing
code from the directory or verifying Git history and archive identity. Omit `--complete` during initial setup to report outstanding
programme files separately. The unit suite includes local checks on the
checkout. To test a single committed revision while others are writing, run

```sh
(
  set -eu
  revision=$(git rev-parse HEAD)
  tree=$(mktemp -d)
  trap 'rm -rf -- "$tree"' EXIT
  git archive "$revision" -- . ':(exclude)archive' | tar -x -C "$tree"
  python3 -B scripts/check_workflow.py --revision "$revision" --complete
  cd "$tree"
  python3 -B -m unittest discover -s tests
)
```

The committed HTML guide needs no network access. To rebuild it from the
[Markdown source](notes/overview.md), use Python 3 and `fmd` on the command
path. The [renderer](notes/render.py) was tested with `fmd 0.4.2`.

```sh
python3 -B notes/render.py
python3 -B notes/render.py --check
```

See the [workflow attribution](NOTICE.md) and [GNU AGPL version 3](LICENSE).
