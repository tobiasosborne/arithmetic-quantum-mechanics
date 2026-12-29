# P06 · Primitive cuts and correspondences

**Open target.** Which open interfaces carry cohomology and its full correspondence algebra?

**Export** `P06.motives@1 : CutLaw -> Motive`

**Assume** `P03.geometry@1 : Geometry`

**Later joins** `J.cut@1`, `J.transport@1`

## Strongest aim

Recover functorial motives and positive cohomology from cuts. Start with
all smooth projective geometrically connected curves over finite fields.
Require the full correspondence and Tate comparison. Extend to smooth
proper varieties, families, all weights and the strongest supported theory
of open or singular spaces. Classify which parts admit a Hilbert realization.

**Inputs.** CutLaw consists of D.Law, D.View and D.Cut, a fixed calculus
of open histories, local update, coherent closure and accessible
correspondences. Where indexing requires a Geometry record, specify the
exact chart and descent fields used. Do not initialize the cut with
counts, a zeta numerator, prescribed eigenvalues, an existing cohomology
space, Jacobian or primitive projector.

**Output.** Motive gives the trace ideal, additive and idempotent
completion, a comparison with numerical motives and a positive realization
with duality, products, twists and base change. For each curve C of genus g
over $\mathbb F_q$ build $K_C$ of dimension $2g$ and a unitary $U_C$,
including all multiplicities. Derive independently, for every $r,s\ge1$,

$$
\#C(\mathbb F_{q^r})=1+q^r-q^{r/2}\operatorname{Tr}(U_C^r),
\qquad U_{C_{\mathbb F_{q^s}}}\simeq U_C^s .
$$

Seek the same full cohomological trace and correspondence laws in higher
dimension. Test equation independence with a single rule uniform in families.

**Arrows and equivalence.** Classify admissible open interfaces modulo
equality in every surrounding experiment. With covariant Jacobians seek
$\mathrm{Hom}_{\rm op}(K_C,K_D)\cong
\mathrm{Hom}_{\mathbb F_q}(J_C,J_D)\otimes_{\mathbb Z}\mathbb C$,
including composition and adjoints from polarizations. Compare both to
Frobenius intertwiners. Specify any coefficient or realization choices.
A classical Tate theorem needs a separate bridge to this operational Hom.

## Decisive tests

**First question.** Can cutting and gluing canonically separate constant
and volume sectors while retaining a positive primitive space and all
its maps, before the first trace is evaluated?

**Adapter.** Exhibit the map from P03 presentation changes to open
intertwiners. Specify independent comparisons to P07 survivors and P08
pairings and to the P11 transport action. None supplies the primitive cut.

**Obstruction.** Repeated eigenvalues can hide independent responses.
Test detector completeness on full endomorphism spaces and a nontrivial
isogeny. Test the finite-order update obstruction at trace −1 over
the field of order three on p. 14. If the trace quotient is too small,
prove the exact kernel and construct a separating family or the strongest
faithful quotient.

**Composition.** Compare convolution of two correspondences with gluing
their interfaces, including units, duals, adjoints, tensor and scalar
extension. Test base extension followed by another extension on all maps.

## Working agreement

Read [proposal pp. 2, 5, 7–9 and 14](../../../proposal/Arithmetic-from-interference.pdf#page=2)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/06-motives/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P06.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
