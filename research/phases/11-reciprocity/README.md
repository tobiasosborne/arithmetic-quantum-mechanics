# P11 · Transport, modifications and dual symmetry

**Open target.** Do independently built propagation laws agree on all linked probes?

**Export** `P11.reciprocity@1 : LegLaw -> Matching`

**Assume** `P03.geometry@1 : Geometry`, `P09.adelic@1 : GlobalField`

**Later joins** `J.transport@1`

## Strongest aim

Construct the full global transport–modification correspondence for
arbitrary ranks, reductive symmetry and global fields. Recover the dual
symmetry from fusion itself. Prove matching on every linked open and
closed experiment, an inverse with exact packet and multiplicity data,
local–global compatibility, ramification, functorial transfer and positive
gluing in the full range where it is possible.

**Inputs.** LegLaw gives two independently defined D.Law systems. The first
uses covers, paths, Frobenius, creation and recombination. The second uses
local modifications with level, relative position, stabilizer weights and
convolution. Specify the Geometry and GlobalField fields needed for each.
Forbid a supplied common parameter, dual group, spectral matching, Jacobian
or table of Hecke eigenvalues in a claimed operational reconstruction.

**Output.** Matching gives intrinsic recognition of both systems, their
joint comparison and inverse on sectors or packets, symmetry reconstruction,
multiplicity, local factors and the precise range of unitary realizations.
For every leg family, invariant creation u and effect v construct a
modification operator independently with matching sector action recovering

$$
v\big((\rho_1(\gamma_1)\otimes\cdots\otimes\rho_m(\gamma_m))u\big).
$$

Specify the operator version when scalar eigenvalues are insufficient.
Include colliding legs, bad places, level change and the strongest
extension beyond the discrete spectrum. Separate classical comparison
inputs from operationally reconstructed ones.

**Arrows and equivalence.** Compare simultaneous frame changes, conjugacy
of parameters, packet equivalence and unitary intertwiners. Type the
variance of pullback, pushforward, tensor, fusion, duals, adjoints,
coefficient changes and functoriality under maps of dual groups.

## Decisive tests

**First question.** Which mixed coefficients determine the relative
alignment of several transports, and which independently constructed
modification operations recover them uniformly in rank and level?

**Adapter.** Supply Frobenius and local-factor conventions to P12 and
P13, including inertia and normalization. Compare correspondence actions
to P06, descent defects to P10 and coefficient realizations to P05.
Explicitly separate unitary, graded and distributional actions.

**Obstruction.** Use rank-one torsors and rank-two mixed loops to expose
loss under one-leg marginals or independent choices of frames. If full
matching fails, classify the missing symmetry, sector or extension data
and construct the sharp packet or enlarged comparison that survives.

**Composition.** Compare concatenation with weighted convolution including
stabilizers. Check fusion of three legs in both orders, commuting disjoint
places, colliding modifications and composition of changes of level.

## Working agreement

Read [proposal pp. 2, 6–7 and 10–14](../../../proposal/Arithmetic-from-interference.pdf#page=2)
as leads. Follow the [brief](../../BRIEF.md) and [interfaces](../../INTERFACES.md).
Begin now with explicit hypotheses. Write only in
`research/phases/11-reciprocity/astra/`. Commit the dated [ledger](astra/README.md)
early, then each milestone. Number local claims from `P11.1`.
Examples alone cannot finish this phase. All claims await signed review
by a different model.
