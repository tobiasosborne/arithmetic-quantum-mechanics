# P08 · Physical pairings and purity

**Open target.** Can positive interference force the right weights and multiplicities independently?

**Export** `P08.purity@1 : ResponseLaw -> Pairing`

**Assume** none

**Later joins** `J.cut@1`

## Strongest aim

Force purity by an independent physical pairing for all smooth projective
curves and then all weights in higher-dimensional geometry and families.
Recover the full multiplicity spaces, adjoints and transport. Determine
the appropriate filtered or graded replacement for mixed data. Explain
exactly which physical compatibility conditions imply each inequality.

**Inputs.** ResponseLaw gives D.Law, D.Cut, a locally defined time step,
indexed probes, reflection and gluing. Supply only physically specified
positivity rules and independently justified arithmetic comparisons.
Do not assume the target Gram inequality, pure spectrum, normalized
unitarity, P06 primitive realization, P07 cancellation or P13 transfer.
Keep any separately used power-sum and functional-equation input explicit.

**Output.** Pairing gives a positive realization of reflected histories,
the null quotient, a complete multiplicity-bearing family, operator and
adjoint, and an independent arithmetic evaluation. In the curve case
derive before assuming a unitary that for $i,j\ge0$

$$
H_{ij}=q^{\min(i,j)}a_{|i-j|},\qquad
a_0=2g,\quad a_r=1+q^r-\#C(\mathbb F_{q^r})\quad(r>0).
$$

Explain the projection off the two rulings, negative intersection sign,
self-intersection, inseparability factors and multiplicity. For each weight
w seek the physical mechanism forcing unitarity after scaling by
$q^{-w/2}$. State separately what implies semisimplicity, absolute values,
integral multiplicities and recovery of all open responses.

**Arrows and equivalence.** Type indexed probes, the actions of
correspondences and their adjoints, and transformations preserving the
form before and after the radical. Include transport in families,
base extension, products and the duality between complementary weights.

## Decisive tests

**First question.** Which physically preparable coherent superposition
forces a negative candidate arithmetic squared norm to be impossible
without computing any root?

**Adapter.** Give the independent cut-to-intersection dictionary, then
propose isometries to P06 and P07 retaining every probe label. State the
test functions and limits needed for the P12 function-field comparison.
These are later comparisons and cannot be premises for this pairing.

**Obstruction.** Test the q = 5 formal numerator on p. 9 and the repeated
factor $(1+5T^2)^2$. Classify the deficiency of scalar cyclic observations.
If an independent Gram mechanism fails, prove the limitation of the
available contexts and construct sufficient additional probes or the
sharp family of inequalities they do support.

**Composition.** Compare two time steps with one combined step and
the two orders of gluing with a correspondence. Test the adjoint,
degree factors and rank under successive scalar extensions, including
coalescing eigenvalues.

## Working agreement

Read [proposal pp. 7–9 and 13–14](../../../proposal/Arithmetic-from-interference.pdf#page=7)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/08-purity/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P08.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
