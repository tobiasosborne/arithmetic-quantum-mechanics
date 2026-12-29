# Arithmetic from interference

*Arithmetic quantum mechanics · 29 December 2026*

Imagine four laboratories. An observer can borrow a copy of a prepared
state from each lab and return the copies in cyclic order. The observer
has no shared names for the outcomes. Each lab can recalibrate its own
equipment. What can anybody learn about the world they share?

In the [proposal](../proposal/Arithmetic-from-interference.pdf#page=16),
two worlds agree on every group of three labs. The recalibrations can
conflict when the fourth joins. The extra comparison can tell two curves
apart. The answer can depend on which lab roles the observer remembers.

These examples are exploratory. The general reconstruction problem is open.

> Which arithmetic objects can an observer recover from the comparisons
> alone? In the other direction, which physical experiments does that
> arithmetic allow?

## Recover the maps

First specify what a laboratory can prepare, connect, repeat and read.
Fix these rules before selecting the space to recover. Giving each
device a button labelled by an arithmetic map would disclose the answer
in the description of the experiment.

Write $E(X)$ for the probes over a space $X$. A map of spaces should
pull probes back. The two arrows point in opposite directions.

$$X \longrightarrow Y \qquad E(Y) \longrightarrow E(X)$$

Now start with a comparison of probes. When does it come from a map?
Could several maps give the same comparison? We want to describe all
the ambiguity and explain how successive comparisons compose.

[P01](../research/phases/01-foundations/README.md) asks for such a recognition
test. [P02](../research/phases/02-rings/README.md) tests it on all
finite rings, even those with nilpotents.
[P03](../research/phases/03-geometry/README.md) asks what survives changes
of equations, passage to covers and variation in families.

## Ask what a laboratory can do

Suppose a correspondence gives a linear map. Can a lab implement it
every time? The operator may need rescaling to describe one outcome.
Its scale affects the success rate. Losing that information may
change the prediction for a composite operation.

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

[P06](../research/phases/06-motives/README.md) seeks this space and its
correspondences. [P07](../research/phases/07-graded/README.md) asks what
produces the signs of a graded trace.
[P08](../research/phases/08-purity/README.md) seeks a positive pairing that
explains the sizes of Frobenius eigenvalues.

Compare the three constructions on the open wires. Agreement after
closing them could hide the missing modes.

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

[P12](../research/phases/12-analytic/README.md) starts with local operations.
Can they produce the explicit formula as a squared norm, including the
terms at infinity? The construction cannot consult a list of zeros.

[P13](../research/phases/13-transfer/README.md) starts with known
results. What positivity, dynamics and multiplicities follow? What carries
over to other families? The [2026 source update](../PLAN.md#2026-rh-results-supersede-the-original-framing)
explains the change of objective since the proposal.

If the two routes meet, they should agree on a common space of tests,
with the same signs, weights and domains.

**All thirteen targets remain open.**

See the [register](../research/README.md)
for proof status and the [handoff](../PLAN.md#current-handoff) for the next steps.
