# P04 · Many-body information and protection

**Open target.** Which arithmetic differences survive local constraints, noise and coherent superposition?

**Export** `P04.physics@1 : Network -> Prediction`

**Assume** `P02.rings@1 : RingModel`, `P03.geometry@1 : Geometry`, `P05.absolute@1 : Apparatus`

**Later joins** `J.physics@1`

## Strongest aim

Classify the full hierarchy of many-body distinguishability, coherent
error correction and stable phases selected by arithmetic comparison laws.
Seek connected sequences of bounded degree with bounded site dimension,
interaction range and strength, and nonvanishing precision. Require an
arithmetic invariant to predict a new correlation, forbidden operation,
protected sector or dynamical degeneracy with quantitative robustness.

**Inputs.** Network gives a family of graphs, local algebras and allowed
dynamics, D.Law, D.View for every accessible region, noise channels,
calibration resources and an access model. Distinguish shared-register
dimension from local dimension. For a code require a common tensor
factorization and encoding isometry. Use only declared RingModel or
Geometry labels for calibration and Apparatus gates for readout. Investigate
what can be recovered without them.

**Output.** Prediction gives the least distinguishing support after
compatible recalibration, optimal settings, copies, depth, samples, memory
and precision or matching scaling bounds. Relate them to geometric
invariants. Classify correctable erasures, coherent recovery and phase
stability under specified perturbations and equivalences. State a withheld
joint measurement and its forced range over all arithmetic completions.
Supply a physical competitor or an exclusion proof and name the assumption
falsified by a discrepancy.

**Arrows and equivalence.** Restrict regions contravariantly. Physical
channels and encodings act forward, observables by adjoints. Separate
simultaneous gauge, region-dependent matches and robust phase equivalence.
Track physical rates, leakage, postselection, finite-depth equivalence and
any uniform gap through the thermodynamic limit.

## Decisive tests

**First question.** Can unbounded distinguishing order persist under all
local bounds with a uniform signal? Separate reusable outcomes from fresh
samples. Test coherent alternatives on the full matrix of local observables,
including every off-diagonal entry. For code projector P and the declared
error family test $P E^\dagger F P = c_{E,F}P$ for every pair of errors.
Give the corresponding quantitative recovery requirement in the noisy case.
Use the dimension-49 collision protocol and the anonymous fifth-ray test
on p. 17 to distinguish copy cost from calibration and repetition cost.

**Adapter.** Compile an inferred arithmetic map or obstruction into a
local experiment with a noise budget, preserving access assumptions.
Pass the induced calibration obstruction to P01 and the minimal gate and
orientation resources to P05.

**Obstruction.** Probe independent matches that cannot be synchronized,
and alternatives with equal diagonal marginals but leaking coherence.
If protection or finite separation fails, prove the limiting bound,
construct an attaining protocol or identify a necessary extra resource,
then recover the strongest error-correcting or phase statement it permits.

**Composition.** Compare successive erasures and recoveries with their
composite, and two arithmetic transfers with a direct implementation.
Propagate errors, locality radii, calibration and success costs explicitly.

## Working agreement

Read [proposal pp. 1–5, 14 and 16–18](../../../proposal/Arithmetic-from-interference.pdf#page=1)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/04-physics/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P04.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
