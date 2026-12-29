# Arithmetic from interference

*Arithmetic quantum mechanics · 29 December 2026*

Imagine four laboratories. An observer can borrow a copy of a prepared
state from each lab and return the copies in cyclic order. The observer
has no shared names for the outcomes. Each lab can recalibrate its own
equipment. What can anybody learn about the world they share?

The [proposal](../proposal/Arithmetic-from-interference.pdf#page=16) poses
a puzzle. Two candidate worlds can agree on each group of three labs,
yet require incompatible recalibrations when the fourth joins. The
proposal's examples use the extra comparison to distinguish curves.
Changing which laboratory roles are remembered can change the answer.
These are exploratory examples. The general reconstruction problem is open.

> Which arithmetic objects can an observer recover from the comparisons
> alone? In the other direction, which physical experiments does that
> arithmetic allow?

## Recover the maps

First specify what a laboratory can prepare, connect, repeat and read.
Fix these rules before selecting the space to recover. Giving each
device a button labelled by an arithmetic map would disclose the answer
in the description of the experiment.

Call the experiments over a space $X$ its probes $E(X)$. A map of spaces
should let an observer pull a probe back along the map. This reverses
the arrow.

$$X \longrightarrow Y \qquad E(Y) \longrightarrow E(X)$$

The difficult direction starts with a comparison of probes. When does it
come from a map? Could several maps give the same comparison? A compelling
answer would describe all the ambiguity and explain how two successive
comparisons compose. [P01](../research/phases/01-foundations/README.md)
asks for that recognition principle. [P02](../research/phases/02-rings/README.md)
tests it on all finite rings, even those with nilpotents.
[P03](../research/phases/03-geometry/README.md) asks what survives changes
of equations, passage to covers and variation in families.

## Ask what a laboratory can do

Suppose a proposed correspondence gives a linear map between experiments.
Can the laboratory carry it out every time? If the operator must be scaled
to describe a successful outcome, its scale determines how often that
outcome occurs. Ignoring the scale may change the prediction for a
composite operation.

[P04](../research/phases/04-physics/README.md) asks for measurable
consequences, resource costs and limits on what local observers can see.
[P05](../research/phases/05-absolute/README.md) asks which operations make
sense across different choices of arithmetic, and which comparison axioms
are needed to justify them. Together they ask what extra control, if any,
a proposed physical implementation uses.

## Cut the experiment open

A closed experiment gives a number. Try leaving some wires open and
allowing different ways to fill the gap. If $a$ and $b$ are two fillings,
reverse one, join them and read the closed experiment with a rule $W$.
A candidate pairing is

$$B(a,b)=W(a^\dagger b).$$

Can this be a physical inner product after we identify fillings whose
difference has zero norm? Can it retain distinct modes even when they
give the same reading? For a curve of genus $g$, the ambition is to
find the primitive space of dimension $2g$ and the maps acting on it
before using point counts to check the answer.

Three groups of questions meet here. [P06](../research/phases/06-motives/README.md)
seeks the space and its correspondences.
[P07](../research/phases/07-graded/README.md) asks where the alternating
signs in a graded trace come from.
[P08](../research/phases/08-purity/README.md) seeks a positive pairing that
explains the arithmetic constraint on the sizes of Frobenius eigenvalues.
The three constructions must be compared on the open wires. Agreement
after closing them could hide the missing modes.

## Put the places together

A collection of local descriptions still leaves a question about how
they fit together. [P09](../research/phases/09-adelic/README.md) seeks
the global field in joint experiments.
[P10](../research/phases/10-descent/README.md) asks whether locally
possible preparations can come from one global preparation. What
observable would reveal an obstruction?

[P11](../research/phases/11-reciprocity/README.md) asks for two independent
ways of propagating probes. One uses transport through covers. The other
modifies a configuration at selected places. The test is agreement for
linked probes, including what happens when two operations are composed.

## Explain a positive norm

There are two routes to compare. [P12](../research/phases/12-analytic/README.md)
starts with local operations and asks for a norm that gives the arithmetic
explicit formula, including the terms at infinity. Its definition cannot
consult a list of zeros. [P13](../research/phases/13-transfer/README.md)
starts with precisely stated analytic results and asks what positivity,
multiplicity and dynamics actually follow, and what transfers to other
families. The [2026 source update](../PLAN.md#2026-rh-results-supersede-the-original-framing)
explains the change of objective since the proposal.

If the two routes meet, they should agree on a common space of tests,
with the same signs, weights and domains. **All thirteen targets remain
open.** Use the [register](../research/README.md) to distinguish proposed
arguments from reviewed results and the [handoff](../PLAN.md#current-handoff)
to find the next decisive checks.
