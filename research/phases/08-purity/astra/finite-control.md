# Can a finite laboratory choose and apply the open probes?

## P08.11 · Finite control without closed time traces · v1 · Proposed

Astra, 2026-12-29. A finite subproblem and a simulation statement
for P08.purity@1 on P08.span@1 with P08.flags@1.

**Inputs.** A finite list of curves over a common finite field, finitely
many finite flat span tables and their daggers, including the step graphs
when desired. Allow the operations of P08.2 and P08.7, fresh coherent
finite indices, algebraic complex control coefficients and exact
arithmetic on real algebraic numbers. Use either exact scalar
probabilities or independent repetitions with controlled error as
below. Select controls only from the allowed tests. Do not query
$C(\mathbb F_{q^r})$, the traces of time powers, the numerator or roots.
Uniformly finite here means termination per finite input and requested
accuracy. The procedure can have very large cost.

**Output.** A terminating selection of the P08.10 column frames for the
generated dagger category. Only null comparisons are needed for its
multiplication table. Only after frame selection are the integer
ranks of the selected projections measured. For any fixed finite circuit
of algebraic arrows, give physical successful blocks converging after
known rescaling to the indexed arrows on unknown encoded inputs, with
joint scale and errors. The choice of frames has the ambiguity in
P08.10. No continuous single choice as the curves vary is asserted.

**Dependencies.** P08.2 at `22ee654`
[filters](code-cut.md#construction-and-proof), P08.4 at
`deb62a8` [kernel algorithm](compiler.md#proof),
P08.3 at `9e7a182` [geometry](surface.md#construction-and-proof),
P08.7 at `212982a` [spans](spans.md#proof), P08.8 at
`9ed3720` [composition](gluing.md#proof), P08.9 at
`9aed68a` [projection ranks](integrality.md#proof)
and P08.10 at `cf1610d` [indexed cut](indexed.md#proof).
The finite algebraic arithmetic and comparisons in the inputs are
control resources. No arithmetic spectrum or precompiled primitive
operator is a resource.

### Choosing frames

**⟨1⟩1.** There is a finite null test for an integral combination of
parallel words $w$.

**Proof.** Include the finitely many labels of $w$ in a single list.
Use the codes for $w,-w,0$ from P08.3 ⟨1⟩3–5 over one finite field
of size $Q$. Denote the success probability in P08.2 ⟨1⟩1 by $x(v)$.

> **⟨2⟩1.** The two joint probabilities $x(w)x(-w)$ and $x(0)^2$
> agree exactly when the filling of $w$ is zero.
>
> **Proof.** Their ratio is $Q^{-[d(w)+d(-w)-2d(0)]}$, where $d$
> is the middle quotient dimension used in P08.2. The exponent in
> brackets is the squared length by P08.2 ⟨1⟩4–6 and P08.3.
>
> **⟨2⟩2.** A nonzero difference is at least $Q^{-M}$ where
> $M=\max(b(w)+b(-w),2b(0))$ and $b(v)$ is the number of middle
> coordinates of the *presentation*.
>
> **Proof.** Both probabilities are integer multiples of $Q^{-M}$,
> since $0\le d(v)\le b(v)$. The number of coordinates is known
> before measuring, by P08.4 ⟨1⟩5.
>
> **⟨2⟩QED.** Exact equality or errors below $Q^{-M}/5$ on each
> probability suffice, using threshold $Q^{-M}/2$ on the difference.
> In particular the controller can request just one Boolean answer.

**⟨1⟩2.** Linear dependence of a list of $r>0$ individual parallel
span words $w_i$ can be decided by finitely many such null tests.
If dependent, one can exhibit a nonzero integral relation.

**Proof.** Take the same coding field and common list throughout.

> **⟨2⟩1.** The unknown physical Gram matrix has integer entries bounded
> in absolute value by
> $H=\max(1,\max_i(b(w_i)+b(-w_i)))$.
>
> **Proof.** Intersections are integral here by P08.3 ⟨1⟩5, as mixed
> differences of integers. Bound diagonal entries by ⟨1⟩1 and
> off-diagonals by Cauchy–Schwarz. This is a proof of a search bound,
> not a measurement of these entries.
>
> **⟨2⟩2.** If the matrix is singular its kernel has a nonzero integer
> vector of maximum absolute coordinate at most $r!H^r$.
>
> **Proof.** If its rank is zero use a coordinate vector. Otherwise
> choose independent columns with a nonsingular minor of full rank
> and one further column. Solve on the minor by determinants, clearing
> the denominator. The column relation holds on all rows since the
> chosen columns span. Determinant expansion bounds every coefficient
> by the claimed number.
>
> **⟨2⟩QED.** The matrix kernel is the space of linear relations
> by positivity. Test all nonzero integer vectors in the finite box
> of ⟨2⟩2 with ⟨1⟩1. If the preceding list was independent, every
> relation has nonzero last coefficient, so it computes the new
> word in that basis.

**⟨1⟩3.** All needed finite algebra and frame data can now be found.

**Proof.** Use raw composites by P08.7. For Frobenius in an affine
coordinate chart the target coordinates map to $q$th powers.
Monomials of exponents less than $q$ span this algebra over the target
by division of each exponent by $q$. Relations follow by eliminating
the source variables and using the target equations as in P08.4 and
P08.3 ⟨1⟩3 / ⟨2⟩3. Thus generation of the step tables itself
requires no census.

> **⟨2⟩1.** Closing word bases under the generators terminates.
>
> **Proof.** Start with identities and add words by one composable
> generator or its reverse at a time, retaining independent words by
> ⟨1⟩2. Each Hom has finite dimension by P08.10 ⟨1⟩2, so the queue
> of independent words is finite. At termination the spans are
> invariant under prepending each generator. Induction on length
> covers all words. The same test gives structure constants for
> products and daggers of basis words.
>
> **⟨2⟩2.** Frame selection uses only this table and algebraic arithmetic.
>
> **Proof.** Implement P08.10 ⟨1⟩1–3. Detect nonscalar corners by
> linear algebra. A nonscalar Hermitian element can be chosen with
> algebraic coefficients by taking the Hermitian parts of compressed
> basis words. Its distinct spectral values in the polynomial algebra
> are real algebraic by its finite multiplication matrix, and the
> interpolation projections have algebraic coefficients. Equivalently
> one may enumerate algebraic self-adjoint idempotents in a corner
> until a proper one is found, since the argument just given proves
> such a witness exists. No distinguished element has to be
> diagonalized. Normalize a nonzero connecting word by the positive
> scalar in its initial corner as in P08.10 ⟨1⟩2.
>
> **⟨2⟩3.** The number of flags for a selected representative $p$
> is obtained by measuring its own squared norm to error below $1/3$
> and rounding.
>
> **Proof.** P08.9 ⟨1⟩5 gives the integer gap, and P08.10 ⟨1⟩2
> fixes the same number for every equivalent piece. To see the test
> is finite one can use the coherent finite differences below. A
> simpler finite calibration uses just the integral norms from
> ⟨1⟩1 on the basis words **occurring in $p$** and their pairwise
> sums. Compare the joint probabilities against the finite grid
> $Q^{-j}$ for $0\le j\le M$ to recover the two exponents, then
> polarize their difference. All integral-word products are real by
> P08.3. Apply the algebraic coefficients of $p$ and their conjugates.
> This optional calibration may implicitly reveal moment information.
> It does not choose the algebra, the projections or the action.
>
> **⟨2⟩QED.** The table was produced from zero relations alone.
> Identification of a projection's trace by ⟨2⟩3 gives exactly
> the control size needed by P08.10 ⟨1⟩4. The table can itself
> determine arithmetic invariants. No claim of information-theoretic
> secrecy is intended.

**⟨1⟩4.** For any $\delta\in(0,1)$, independent repetitions suffice
for the finite choices with error probability at most $\delta$.

**Proof.** For the $j$th requested Bernoulli mean with absolute tolerance
$\epsilon_j>0$, use more than $2^j/(4\delta\epsilon_j^2)$ repetitions.
The variance of the mean is at most the reciprocal of four times that
number. Applying the expectation bound to the squared deviation gives
failure probability at most $\delta 2^{-j}$. Condition on the previous
choices being correct, then sum the probabilities of a first failure.
For the grid in ⟨1⟩3 / ⟨2⟩3 use the tolerance in ⟨1⟩1. To guarantee
termination even on a bad transcript, cap the number of independent
words in each Hom by the product of the two identity norm bounds from
⟨1⟩2 / ⟨2⟩1. Use finite algebraic matrix computations in ⟨1⟩3 /
⟨2⟩2, aborting on inconsistent tables or failed splitting. At most
the dimension of an endomorphism space many orthogonal nonzero
pieces can occur, since they are linearly independent. On a correct
transcript none of these caps aborts.

### Physical transmission

**⟨1⟩5.** Fix a finite circuit and all its frames. There are common
finite physical spaces and matrices $E_{C,N}$ encoding each basis,
and matrices $E^X_N$ encoding the columns after raw gluing of
$X:C\to D$, such that
\[
  E_{C,N}^\dagger E_{C,N}=I+O(N^{-1}),\qquad
  \|E^X_N-E_{D,N}K(X)\|=O(N^{-1/2}).
\]
Constants here depend on the fixed finite command list. No assertion
is uniform in an unbounded circuit or in genus.

**Proof.** Use the same algebraic closure and choose a common finite
field of definition for the arithmetic codes. For each required pair
of endpoint types take one common list containing all its letters
from frames and raw composites. Use the tensor product of its
P08.2 successful reference states over the finitely many pairs.
Use orthogonal output tags for the direct summands and flags.

> **⟨2⟩1.** Each finite column is a sum of the form
> $\sum_\nu c_\nu\,|\mathrm{tag}_\nu\rangle\otimes
> \sqrt{N/(2\log Q)}(S_{2w_\nu}-1)\Omega_N$.
>
> **Proof.** Expand $u_i^C/\sqrt{m_\lambda}$ in raw words as in
> P08.10 ⟨1⟩4. In an updated column prepend $X$ to each word
> by the same span gluing, leaving the flag untouched. Within
> a term the shift acts only in its designated tensor factor,
> leaving the other reference states fixed. If a target class
> is absent, its raw output may be retained in an extra tagged
> sector with zero limiting norm.
>
> **⟨2⟩2.** The products between all columns of the same target
> converge to the declared abstract products with error $O(1/N)$.
>
> **Proof.** Orthogonal tags handle distinct summands. Within one
> summand expand the fixed finite combinations. P08.2 ⟨1⟩4–5
> gives the error for each pair. The bound is effective if needed:
> replace each $|B(w,w)|$ there by $b(w)+b(-w)$ using ⟨1⟩1,
> also for differences of labels. Bound the Taylor remainder of
> $e^x$ by $x^2e^{|x|}/2$, and use the explicit tails and
> $d(0)\le b(0)$ of P08.2 ⟨1⟩3.
>
> **⟨2⟩QED.** The abstract columns in the first assertion are
> orthonormal. The differences in the second assertion have zero
> limiting squared norm by P08.10 ⟨1⟩4. Use ⟨2⟩2 and bound an
> operator norm by the square root of the sum of squared column norms.

**⟨1⟩6.** A physical successful block for any one of these matrices
$E$ is $\lambda(E) E$, where
\[
  \lambda(E)=\frac{\sqrt{p_N}}{A(E)}\sqrt{\frac{\log Q}{2N}},
  \qquad A(E)=\max\left(1,\sum_{j,\nu}|c_{j,\nu}|\right).
\]
Here $j$ ranges over input columns and $p_N$ is the product of
the common reference preparation success probabilities of P08.2
⟨1⟩3 / ⟨2⟩1. These can be measured independently. The logarithm
is a readout scale and is not required as a gate.

**Proof.** Use the successful reference-preparation block without
renormalizing, contributing $\sqrt{p_N}$. Select $(j,\nu)$ with
probability $|c_{j,\nu}|/A(E)$ and reject the leftover branch.
Insert its phase. In each branch coherently project the input onto
the designated column by a permutation to a common zero followed
by that zero test, write its output tag and use the controlled
difference $(S_{2w_\nu}-1)/2$. Return the selection register to
its prepared state. This sums the branch maps with their probabilities
as amplitude coefficients, by P08.2 ⟨1⟩2 / ⟨2⟩3. Comparing with
⟨1⟩5 / ⟨2⟩1 gives the stated factor. Keeping success bits
coherently, reversing the circuit and exchanging its fixed input and
success ancillas gives the adjoint successful block. This also implements
the direct norm measurement of ⟨1⟩3 / ⟨2⟩3 for one column $p$,
using enough resolution by ⟨1⟩5 / ⟨2⟩2 and dividing by the known
or independently calibrated scale. Positivity of the lower bound on
$p_N$ in P08.2 permits arbitrarily accurate finite calibration.

**⟨1⟩7.** For an arbitrary unknown input the physical block
$\lambda(E^X_N)\lambda(E_{C,N})S_{X,N}$ with
$S_{X,N}=E^X_N E_{C,N}^\dagger$ simulates the open map. For a fixed
composable list $X_1,\ldots,X_l$, let $\Lambda$ be the product of
these two factors at each step. The total success probability on a
unit vector $\xi$ in the finite input register is exactly
\[
 |\Lambda|^2\,\|S_{X_l,N}\cdots S_{X_1,N}\xi\|^2 .
\]

**Proof.** Chain the blocks of ⟨1⟩6 with distinct success ancillas.

> **⟨2⟩1.** There are isometric encodings $V_{C,N}$ with
> $\|E_{C,N}-V_{C,N}\|=O(1/N)$ for large $N$.
>
> **Proof.** For comparison only, take the polar isometry
> $E_{C,N}(E_{C,N}^\dagger E_{C,N})^{-1/2}$. The eigenvalues of
> the factor inside the inverse square root are within $O(1/N)$
> of one by ⟨1⟩5, so the bound follows from the scalar function
> on $[1/2,3/2]$. For a zero object take the empty isometry.
> This operation does not define the physical cut or its evolution.
>
> **⟨2⟩2.** For one step let
> $\varepsilon_X=\|S_{X,N}-V_{D,N}K(X)V_{C,N}^\dagger\|$.
> It is $O(N^{-1/2})$.
>
> **Proof.** Insert and subtract $V_{D,N}K(X)E_{C,N}^\dagger$.
> Apply ⟨1⟩5, ⟨2⟩1 and submultiplicativity.
>
> **⟨2⟩3.** The error for the whole rescaled block relative to the
> isometrically encoded composite is bounded by
> $\prod_j(\|K(X_j)\|+\varepsilon_{X_j})-\prod_j\|K(X_j)\|$.
>
> **Proof.** Expand in errors at the individual slots. The term
> without errors has the intervening factors $V^\dagger V=1$
> and thus is the encoded composite. Bound all other terms by
> the product of norms and sum.
>
> **⟨2⟩QED.** The product of successful blocks is the joint
> unnormalized amplitude. Its squared norm gives the formula.
> Steps ⟨2⟩1–3 give uniform convergence on the encoded unit sphere
> for each fixed circuit. Actual frame preparation by ⟨1⟩6 adds
> its own scale and the $O(1/N)$ input discrepancy in ⟨2⟩1.

**⟨1⟩QED.** Steps ⟨1⟩1–4 select the frames. Steps ⟨1⟩5–7 simulate
each finite open context and track success, including the two-step
versus combined-step comparison after their respective scalings.
The identity has the encoded-range projection as the limiting
ambient action. Only on the code is it required to act as identity.

### Diagnostics and boundary

An isometry and two successive copies of it have the same normalized
survival on the limiting code. The physical heralds of the composite
circuit and the individual circuits can differ. The product formula
must be used before comparing amplitudes. A branch with zero ideal
output has a vanishing rescaled amplitude, with no claimed stability
of its conditioned state.

A finite generated subcategory may omit new intertwiners.
The result gives an exact terminating algebraic frame choice for any
finite request and a simultaneous realization up to P08.10 gauge.
It does not decide when an arbitrary list already contains every
geometric correspondence. Nor does it assert a positive lower bound
on success as resolution or circuit length diverges.
