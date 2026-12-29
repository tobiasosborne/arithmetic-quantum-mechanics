# A proof someone else can use

A ledger locates a claim. Its study states the theorem and gives the argument.
The [register](../research/README.md) records what a reader may import and
under which hypotheses. The [handoff](../PLAN.md#current-handoff) records what
to try next.

## The statement

Give every reusable statement a stable local ID, a version and a descriptive
heading. Follow the [standing brief](../research/BRIEF.md) and the shared
[interface record](../research/INTERFACES.md#record-for-a-reusable-claim). Put the following information beside the proof.

- **Inputs.** Quantify over the intended class. Type the objects, maps,
  parameters and choices. State the observable data, allowed transformations
  and supplied hypotheses. Mark any inaccessible data.
- **Output.** Give the construction, property or obstruction with its precise
  quantifiers and ambiguity. State whether comparison is by equality,
  isomorphism, equivalence or approximation with an error bound.
- **Laws.** State the direction of each map and the required unit, composition,
  tensor, adjoint, descent or limit laws. Identify which laws are proved here.
  An amplitude, a channel and a conditioned experiment have different types.
- **Dependencies.** Give IDs and exact locations. A supplied object, an open
  hypothesis and an independently recovered object have different provenance.
  Track that distinction through every use.
- **Boundary.** Record the failure test, the hypotheses it probes and the next
  missing implication. Keep conjectures and diagnostics outside the proof.

## Lamport proofs

Name the goal before numbering the steps. Each assertion does one job.
Give it a **Proof.** line citing inputs or earlier steps. Split nontrivial
inferences into local subproofs. Declare where assumptions, witnesses and
case splits begin and end. Close each level with its own numbered **QED**.
A reference to a nested step includes the parent, such as ⟨1⟩2 / ⟨2⟩1.
Expose choices of measures, signs, multiplicities, domains, uniform constants
and orders of limits where they enter.

### Worked example · compatible changes of labels

This example illustrates the notation. It has no programme status and makes
no assertion that an experiment supplies the required labels.

**Inputs.** Take sets $X,Y,Z,X',Y',Z'$, maps $f:X→Y$, $g:Y→Z$ and
bijections $a:X→X'$, $b:Y→Y'$, $c:Z→Z'$. Use the same $b$ for both maps.
For a map $h:U→V$ and bijections $u:U→U'$, $v:V→V'$, define
$T_{u,v}(h)=v∘h∘u^{-1}$.

**Output.** Relabelling preserves identities and
$T_{b,c}(g)∘T_{a,b}(f)=T_{a,c}(g∘f)$ as maps $X'→Z'$.

**⟨1⟩1.** For every bijection $u:U→U'$, $T_{u,u}(1_U)=1_{U'}$.

**Proof.** By definition its value at each $x'∈U'$ is $u(u^{-1}(x'))=x'$.

**⟨1⟩2.** The two displayed maps $X'→Z'$ agree at every $x'∈X'$.

**Proof.** Fix an arbitrary $x'∈X'$.

> **⟨2⟩1.** The first relabelled map sends $x'$ to $b(f(a^{-1}(x')))∈Y'$.
>
> **Proof.** Substitute $a,b,f$ into the definition of $T$.
>
> **⟨2⟩2.** The second sends that point to $c(g(f(a^{-1}(x'))))$.
>
> **Proof.** Apply $c∘g∘b^{-1}$ to ⟨2⟩1 and use $b^{-1}∘b=1_Y$.
>
> **⟨2⟩QED.** The value in ⟨2⟩2 is $T_{a,c}(g∘f)(x')$ by definition.
> The point was arbitrary.

**⟨1⟩QED.** Identity preservation is ⟨1⟩1. Pointwise equality from ⟨1⟩2
is equality of the two functions.

**Diagnostic.** A second study might use a different bijection out of $Y$.
In that case point ⟨1⟩2 / ⟨2⟩2 needs a comparison between the intermediate
labellings. Agreement of the two set sizes supplies no particular comparison.

## Checking a dependency

For an internal import, record the register or local ID, file, section,
step and revision. Spell out the substitution into the cited hypotheses.
For a proposed dependency either prove it here or expose its precise content
as a hypothesis. A closed chain of conditional implications does not establish
any starting hypothesis.

Read each external result in a local copy of the primary text. Make a short
source record that another reader can reproduce.

| Field | What to keep |
| --- | --- |
| Identity | Authors, title, stable link, version or release, retrieval date and content hash where available |
| Location | Theorem or lemma, section, printed page and PDF page if different, or exact declaration and file at a pinned revision |
| Statement used | Domain, assumptions, direction, conclusion, exclusions and convention changes |
| Application | Proof step, substitution and evidence for each hypothesis, including all normalisations |
| Check | What was read locally, what was executed with which version and outcome, what remains unverified |

An abstract, a summary or a citation to a second paper is a lead. If only a
formal statement was inspected, say so separately from a local proof replay.
Keep references to recent results tied to their precise versions. For an
explanation of a known conclusion, identify exactly where its use is allowed
and where an independent construction is still owed.

## Review record

An independent reviewer works in an assigned `reviews/` directory next to
`astra/`. Use one signed verdict per claim and reviewed revision. Name the
proof file and section, restate the exact claim, and report findings by
complete step path. List the hypotheses checked, source checks, unresolved
points, changes since any previous verdict and the exact repairs rechecked.
Include the following metadata with literal field names. Replace the angle
brackets, including those around the chosen verdict. For an accepted
claim, use the same **Claim**, **Scope** and **Depends on** text in the
register row. Keep the **Proof location** relative to the repository root.
The checker compares the statement, assumptions, dependencies and linked
section verbatim.

```text
- Claim ID · <Pnn.k>
- Claim · <exact statement in the register>
- Proof location · <research/phases/NN-slug/astra/file.md#heading>
- Author model · <name and version>
- Reviewer model · <different name and version>
- Reviewed commit · <full Git commit ID containing the proof>
- Proof SHA-256 · <digest of the committed proof file>
- Scope · <exact scope and retained hypotheses>
- Depends on · <comma-separated internal IDs or none>
- Verdict · <Accept, Revise or Reject>
- Signed · <reviewer's signature>
- Date · <YYYY-MM-DD>
```

Obtain the digest from the precise revision, for example with
`git show "$revision:$proof_path" | sha256sum`, using a repository-relative
path. For a proof split across files, register its supporting claims and
pin their proofs too. The coordinator links each accepted proof and verdict
in the corresponding register row. A revision of a proof needs a new check.
The signature records who takes responsibility. Format and digest checks
alone cannot verify identity, review quality or mathematical correctness.
