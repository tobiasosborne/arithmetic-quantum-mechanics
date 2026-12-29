# P12 · The explicit formula as a physical norm

**Open target.** Can one obtain the full pairing and dynamics from local operations alone?

**Export** `P12.analytic@1 : LocalDynamics -> NormModel`

**Assume** `P09.adelic@1 : GlobalField`, `P11.reciprocity@1 : Matching`

**Later joins** `J.norm@1`

## Strongest aim

Derive the full explicit formula as a physical pairing and dynamics
from local quantum operations. Cover function fields, number fields
and the broadest justified L-function families with archimedean, bad
and polar terms. Recover spectral multiplicity and functoriality.
Recent RH theorems are available. The independent physical construction
and its extension beyond their scope are the research targets.

**Inputs.** LocalDynamics gives D.Law, D.Place, local D.Factors, oriented
tests, gluing and admissible regulators. Specify which GlobalField and
Matching fields are used. Build the state, inner product and update
without zero lists, a fitted spectrum, target positivity or a quotient
whose positivity is imported from RH. Derive local terms, conductor and
pole corrections from the admitted operations. Mark any separately
supplied analytic facts.

**Output.** NormModel gives a physical Hilbert space, an explicit map Ψ,
strongly continuous dynamics with self-adjoint generator and domain,
multiplicity-bearing probes, and a trace or distribution of stated kind.
For ordinary zeta use $g\in C_c^\infty(\mathbb R_{>0})$,
$\widetilde g(s)=\int g(x)x^{s-1}dx$,
$\widetilde g(0)=\widetilde g(1)=0$ and
$f_g(x)=\int g(xy)\overline{g(y)}\,dy$. Require on the entire domain

$$
\|\Psi(g)\|^2=-\sum_v\mathcal W_v(f_g)
=\sum_\rho\widetilde g(\rho)\overline{\widetilde g(1-\bar\rho)} .
$$

Separate the left construction from the explicit formula on the right.
Prove the polarized identity, convergence and regulator independence.
Give the precise variant for each family, including duals, poles and
signed terms. Determine when a genuinely positive realization exists.

**Arrows and equivalence.** Type inclusion of places, extension of support,
change of test convention, local intertwiners and change of global field.
Specify invariant dense domains, measure constants, covariance, null
spaces, spectral versus trace equivalence and the strength of every limit.

## Decisive tests

**First question.** Can local gluing recover an archimedean and a finite
term with the correct sign and both subtraction modes, coherently as the
place set and support grow? Seek uniform bounds over the full test space.

**Adapter.** Convert between centered log-scale and unshifted Mellin tests.
Identify the function-field pairing with the independent P08 construction
and the P11 factors with local operators. Compare with P13 consequences
in a separate claim recording all external assumptions.

**Obstruction.** Test an omitted polar term, a signed divisor and a
regulator-dependent limit. Separate Gibbs energies, channel spectra and
explicit-formula zeros. If a positive physical construction fails, prove
an exact obstruction and construct the strongest corrected or relative
realization, identifying what would restore positivity.

**Composition.** Compare successive place additions and two cutoff
changes with direct enlargement. Test the order of limits, two successive
dilations, their adjoints and transport through an extension.

## Working agreement

Read [proposal pp. 7–10 and 12–14](../../../proposal/Arithmetic-from-interference.pdf#page=7)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/12-analytic/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P12.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
