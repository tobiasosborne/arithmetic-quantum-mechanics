# P07 · Graded histories and trace laws

**Open target.** What local differential produces arithmetic signs and cancellations on vectors?

**Export** `P07.graded@1 : HistoryLaw -> Complex`

**Assume** `P05.absolute@1 : Apparatus`

**Later joins** `J.cut@1`

## Strongest aim

Construct an intrinsic graded complex of comparison histories for arbitrary
curves and higher-dimensional families. Derive statistics, signs, all
cancellations and the full trace and determinant laws at chain level.
Recover the primitive sectors without being given their dimensions or
Frobenius roots. Characterize uniqueness up to the correct homotopy relation.

**Inputs.** HistoryLaw consists of D.Law and D.Cut, tensor, local
creation and merging of histories, refinement, degree, coefficients and
an update rule. Assume exactly the required Apparatus exchanges and
controls when using them. Specify any finiteness, completion, orientation
or invertibility hypotheses. Do not feed point counts, a differential
chosen from the final trace, a target parity list or a primitive spectrum
into the construction.

**Output.** Complex supplies spaces $C_d^i$ for total degree d, local
$Q:C_d^i\to C_d^{i+1}$, $Q^2=0$, a commuting weighted update F, and
explicit cancellation on vectors with surviving classes and multiplicities.
Derive the two universal even modes and the odd primitive object for
curves. Seek all weights and gradings in general. Prove for every degree
and extension the comparison of divisor or cycle histories with the
graded symmetric construction. In the curve case require

$$
\sum_{D\ge0}T^{\deg D}
=\prod_{x\in |C|}(1-T^{\deg x})^{-1}
=\frac{\det(1-TF_{\rm prim})}{(1-T)(1-qT)} .
$$

Separate the formal identity from the chain equivalence and explain the
choice of signs by measured exchanges. Distinguish weighted updates from
physical evolution.

**Arrows and equivalence.** Specify the variance of chain maps induced
by changes of presentation, correspondences, refinements and extension.
Record strict equality, coherent homotopy, quasi-isomorphism or equality of
supertraces separately. State when cancellation commutes with adjoints.

## Decisive tests

**First question.** Which local two-step relations enforce nilpotence
and cancellation before closure while leaving exactly the desired
survivors? Give a contracting homotopy or an equally explicit mechanism.

**Adapter.** Compile P05 permutations into graded symmetrizers with
the necessary scalar hypotheses. Define comparison maps from survivors
to P06 cuts and P08 responses without assuming either identification.

**Obstruction.** Test an invisible even–odd pair, collisions of points
and a coefficient where projector normalization fails. If traces do not
select the complex, classify the ambiguity and construct the strongest
canonical replacement with a verifiable extra local rule.

**Composition.** Compare two successive merges in both orders, check
signs under interchange and the induced map of a composite correspondence.
Test the cancellation under two extensions and through a change of equation.

## Working agreement

Read [proposal pp. 2, 6–9 and 14](../../../proposal/Arithmetic-from-interference.pdf#page=2)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/07-graded/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P07.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
