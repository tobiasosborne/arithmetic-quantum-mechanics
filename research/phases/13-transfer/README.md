# P13 · Rigorous transfer of current advances

**Open target.** Exactly which positive forms and comparison laws follow from verified inputs?

**Export** `P13.transfer@1 : SourceFamily -> Transfer`

**Assume** none

**Later joins** `J.transfer@1`

## Strongest aim

Turn the strongest verified RH, L-function and related advances into
a general, composable transfer theorem. Extract the mechanism behind
the estimates where possible. Seek precise necessary and sufficient
conditions for transporting analytic structure, positivity, dynamics
and multiplicity to new families. Give independent source records that
other phases can use now. A bibliography, one zeta specialization or
a formal restatement of known conclusions cannot finish the phase.

**Inputs.** SourceFamily gives D.Source records, D.Factors, the exact
scope of each theorem, and a dictionary for characters, representations,
Euler factors, continuation, divisors, poles, test functions and measures.
Prove every dictionary entry you use. Distinguish verified formal targets,
source statements, independent checks you ran, and interpretations still
requiring a theorem. No phase output is required.

**Output.** Transfer gives the strongest valid result by family, a reusable
criterion for extension, and explicit maps into analytic distributions,
signed forms or positive spaces with dynamics, multiplicity and bounds.
Separate localization, positivity, explicit formula, realization and
an independent derivation from physical inputs. Identify the weakest
additional input for each missing implication. Test other relevant new
advances at their exact scope, including any needed continuation or
growth theorem.

**Arrows and equivalence.** Type direct sums, duals, twists, induction,
restriction, omitted factors, changes of field and normalization wherever
defined. State which maps preserve a divisor, intertwine a form, descend
to a quotient or induce a unitary equivalence. Track polarity, local
corrections and multiplicity through each operation.

## Current source boundary

Consult the [Clay update of 23 December](https://www.claymath.org/news/millennium-prize-problems-update-2/),
the [community formalization](https://github.com/leanprover-community/riemann-hypothesis)
and [Sutherland's verification record](https://math.mit.edu/~drew/erh/index.html)
for family 384 at `0a7d702ba75d`, including the 24 December rerun.
Read the pinned declarations and solutions. Check the different scopes of
ordinary RH, primitive and imprimitive Dirichlet statements, continued
Dedekind zeta functions, finite-order Hecke characters and Artin
representations of finite Galois groups. In particular
`exists_artinLFunction` allows poles on the critical line in the open
strip. Inspect the Euler factors at inertia invariants and finite omissions.
Do not infer Artin holomorphy, unsigned positivity, arbitrary automorphic
GRH, or a physical cut construction from this statement.

## Decisive tests

**First question.** What exact conditions on a completed signed divisor and
test space permit a positive quotient with the intended multiplicity, and
which of these conditions does each pinned theorem actually supply?

**Adapter.** Supply P11 with a local factor and Frobenius dictionary and
P12 with the map between centered log-scale tests and unshifted Mellin
tests, including polar constraints, involution, scale and convergence.
Label outputs using external positivity separately from structural ones.

**Obstruction.** Try a pole on the line, a missing Euler factor, an
imprimitive twist or a nonseparating test space. Prove what fails and
construct the best corrected or signed conclusion with explicit boundary
terms. Seek a transferable proof mechanism beyond the list of inputs.

**Composition.** Compare two successive transfers with their composite,
including correction terms, then reverse a normalization change. Check
the direct-sum law, null spaces and multiplicity before and after transfer.

## Working agreement

Read [proposal pp. 7–13](../../../proposal/Arithmetic-from-interference.pdf#page=7)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/13-transfer/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P13.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
