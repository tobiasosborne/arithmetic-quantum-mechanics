# Can an unknown transmission be tested with only comparison hardware?

**Proposed · P02.rings@1 · v1.** There are two resource conventions.
Use the first for recognition and the second only where explicitly stated.

* **Exchange access.** Prepare the named rays, meaning persistent control
  handles without vector labels. Measure in the available bases. Apply
  permutations of like registers coherently controlled by a finite
  ordinary ancilla, on which arbitrary calibrated states, unitaries and
  quadrature readout are allowed. Retain the control through a tested
  operation and record the joint success flag. Equal-dimensional registers
  at separate ends need not share a basis. Do not assume interconversion
  by a common unitary or any programmable gate on the physical register.
* **Calibrated control.** In addition allow synthesis of specified finite
  isometries expressed in the decoded orthonormal bases, or equivalently
  unitary extensions with blank ancillary inputs. This extra control gives
  a useful optimal benchmark. The exchange construction below supplies
  a quantified heralded implementation without assuming it.

Both conventions use finite-dimensional complex quantum mechanics.
An unknown operation is memoryless with a declared emitted system and a
classical branch flag. A table alleged to describe one is tested for
compatibility with this model. Unauthorized side channels or arbitrary
history dependence are outside that promise.

## Results and proofs

### P02.7 · Branch tomography and exact positivity test

**Inputs.** Accepted anchored devices of dimensions $d,e$ as in
P02.1. Supply exchange access and one use per run of a candidate
trace-nonincreasing completely positive operation
$\Phi:M_d(\mathbb C)\to M_e(\mathbb C)$, or a proposed table of the
following readings. Allow an arbitrary finite list of distinguishable
branches. Write $E_{ij}$ for matrix units in the P02.1 coordinates,
$P_i$ for source coordinate rays, $F$ for their flat vector projector
and $P'_k,F'$ for the analogous target projectors.

**Output.** One can recover every entry of the map, including the branch
weight. With a control in $|+\rangle$, prepare $P_i,F,P_j$ and on its
one arm apply the inverse left cycle, on its zero arm do nothing. Keep
the first register, trace the others, pass the first through the branch,
append $P'_l,F',P'_k$, and perform the same operation with the inverse
left four-cycle. Read twice the control's $01$ entry **without dividing
by success probability**. The resulting complex number is
\[
                        \frac{\Phi(E_{ij})_{kl}}{de}.              \tag{4}
\]
This needs $d^2e^2$ index tuples with two real quadratures per branch.
Form $J_\Phi=[\Phi(E_{ij})]_{ij}$. The exact image for an instrument
with all branches reported is
\[
                      J_\Phi\ge0 \text{ for each branch},\qquad
                   \sum_\Phi\operatorname{Tr}_{\rm out}J_\Phi=I_d.
\]
Use $\le I_d$ if the remaining failure outcomes are unspecified.
The nonzero single-amplitude branches are exactly rank one, with one
matrix $K$ determined modulo one phase and satisfying $K^*K\le I$.
For general branches the minimum number of Kraus terms equals the
rank, with the whole decomposition freedom given below.

**Depends.** Local P02.1 ⟨1⟩2–5 at
158b5199d13f2b9d76ef59a0fb526a656c99122b on the two anchored devices.
The instrument law on an external control uses the stated complete
positivity convention and a tensor identity on spectators.

**⟨1⟩1.** The controlled cycles yield (4).

**Proof.** Track the $01$ block of the control density matrix.

> **⟨2⟩1.** For the left cycle $S$,
> $\operatorname{Tr}_{2,\ldots,n}[(A_1\otimes\cdots\otimes A_n)S]
> =A_1\cdots A_n$.
>
> **Proof.** The $p,q$ entry is the sum of
> $(A_1)_{p,j_2}(A_2)_{j_2,j_3}\cdots(A_n)_{j_n,q}$.
>
> **⟨2⟩2.** The control off-diagonal after the first partial trace is
> $E_{ij}/(2d)$.
>
> **Proof.** Applying the inverse cycle on the one arm multiplies this
> block on the right by $S$. Use ⟨2⟩1 and $P_i F P_j=E_{ij}/d$.
>
> **⟨2⟩3.** The final $01$ entry equals
> $\operatorname{Tr}(\Phi(E_{ij})E'_{lk})/(2de)$.
>
> **Proof.** Apply the unnormalized branch to the block in ⟨2⟩2.
> Repeat ⟨2⟩1 and trace also the remaining output, using
> $P'_l F' P'_k=E'_{lk}/e$.
>
> **⟨2⟩QED.** The expectation of Pauli $X$ minus $i$ times that of
> Pauli $Y$, assigning zero to other flags, gives twice the $01$ entry.
> Step ⟨2⟩3 is exactly (4).

**⟨1⟩2.** The positive matrix test gives all completely positive maps,
the minimum Kraus count and all choices of Kraus terms.

**Proof.** We include the matrix argument.

> **⟨2⟩1.** Complete positivity implies $J_\Phi\ge0$.
>
> **Proof.** Apply $\mathrm{id}\otimes\Phi$ to the projector without
> normalization on $\sum_i|i,i\rangle$.
>
> **⟨2⟩2.** A positive $J_\Phi$ of rank $r$ yields a realization with
> $r$ Kraus operators.
>
> **Proof.** Factor $J_\Phi=BB^*$ with $B$ of full column rank $r$.
> This follows by successively subtracting the outer product of a
> nonzero diagonal pivot column divided by its diagonal value, meaning
> $vv^*/J_{ii}$ for $v=Je_i$. Completing the square gives a positive
> residual of rank one less. A positive matrix with zero diagonal is
> zero by its two-by-two restrictions. Write column $a$ of $B$ as
> $\sum_i |i\rangle K_a|i\rangle$ with the tensor product understood.
> Block comparison gives $\Phi(X)=\sum_a K_a X K_a^*$ on matrix units
> and hence everywhere. This expression is positive on all amplifications.
>
> **⟨2⟩3.** Every other factor is $BU$ with $UU^*=I_r$.
>
> **Proof.** The range of $BB^*$ equals that of $B$ by equality of
> their orthogonal complements. Thus a second factor has columns in
> this range and can be written $BU$. Apply a left inverse of $B$ and
> its adjoint to the factor equality. The converse follows by
> multiplication. In particular at least $r$ columns are necessary.
>
> **⟨2⟩QED.** This proves both directions, including the empty
> decomposition at zero and the phase freedom for one nonzero column.

**⟨1⟩3.** The trace constraints are exact and include a physical
completion.

**Proof.** Partial trace gives the transpose of $\sum_aK_a^*K_a$ in
the input basis. Transposition preserves positivity and fixes the
identity. A deficit $D_0=I-\sum_{\Phi,a}K_{\Phi,a}^*K_{\Phi,a}\ge0$
can be factored as $L^*L$ by the pivot argument in ⟨1⟩2 / ⟨2⟩2.
Take $L$ into a separate failure space. To insist on the same target
space, use the rows of $L$ as separate terms with a fixed output
vector. Stacking all terms with orthogonal flags is then an isometry.
Forgetting the internal Kraus labels implements the instrument. This
verifies the model, with direct synthesis requiring calibrated control.

**⟨1⟩4.** The readings are complete in all memoryless contexts using
these branches as operations.

**Proof.** Equality of (4) gives equality of the maps on a basis by
⟨1⟩1. Amplification with identities, products with other maps, sums
over unobserved flags and trace give equal outputs by substitution.
Conversely a discrepancy in any entry is exposed by (4). Successive
pure branches have representative $K_2K_1$ and independent branches
on parallel wires have $K_1\otimes K_2$, by expanding $\Phi$ in
⟨1⟩2. Conjugating a basis change at a common wire cancels between
successive maps.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the test, fibre, composition and
observation claim. If extra experimental readings are given they must
also agree with the resulting instrument.

### P02.8 · A universal heralded compiler with no calibrated register gates

**Inputs.** The same anchor access, the two projective measurements
containing the coordinate bases, and a known nonzero matrix
$A=(a_{ji}):\mathbb C^d\to\mathbb C^e$ in the two anchor frames. It can
be any matrix computed after tomography. Let $L=\sum_{ji}|a_{ji}|$.
Assume finite calibrated control amplitudes on the ancillary index set
and heralding on specified measurement outcomes. There is no physical
arrow between the two registers supplied as an input.

**Output.** A single branch implements
\[
                    K=\frac{A}{L\sqrt{de}}                        \tag{5}
\]
up to a common phase. The input state $\rho$ has success probability
$\operatorname{Tr}(A\rho A^*)/(de L^2)$. Keep every other outcome as
failure. The circuit uses $d$ source basis programs, $e$ target basis
programs, one flat target register, one control of dimension at most
$de$, and two controlled swaps per index in a multiplexed operation.
It maximizes the common amplitude scale within this specific bank of
terms with one normalized control preparation and one control projection.
No claim of global exchange optimality is made here.

**Depends.** The P02.1 anchor coordinates as in P02.7. The bank below
is constructed independently of the instrument being tested.

**⟨1⟩1.** A source swap at index $i$ implements the covector
$\langle i|/\sqrt d$ up to common convention phases.

**Proof.** Prepare a bank of all $d$ coordinate vectors, one each.
Swap the input with position $i$. Project every bank position onto
its original ray and the old input slot onto the flat ray $F$.
Only the changed bank position contributes $\langle i|\psi\rangle$,
and the old input slot contributes $\langle F|i\rangle=1/\sqrt d$
in the anchor convention.

**⟨1⟩2.** A target swap at index $j$ produces $|j\rangle/\sqrt e$.

**Proof.** Start the target at the flat vector, swap it with bank
position $j$ and project each target bank position onto its original
ray. The changed position contributes $\langle j|F'\rangle=1/\sqrt e$.
In both banks rephasing any preparation or any final testing vector
contributes one common phase independent of the selected index. Every
arm uses the same preparations and the same final outcomes.

**⟨1⟩3.** Coherent control of the two swaps yields (5) with the
stated optimality in this bank.

**Proof.** Use initial coefficients
$u_{ji}=\sqrt{|a_{ji}|/L}\,\operatorname{phase}(a_{ji})$, with zero
when the coefficient vanishes, and project onto coefficients
$v_{ji}=\sqrt{|a_{ji}|/L}$. Their product weights are $a_{ji}/L$.
Steps ⟨1⟩1–2 then sum to (5). For any normalized controls $u,v$,
$\sum_{ji}|u_{ji}\bar v_{ji}|\le1$ by Cauchy–Schwarz. The matrix
units are independent, so a common scale cannot be larger.

**⟨1⟩4.** The implementation works coherently with spectators and
arbitrary subsequent instruments.

**Proof.** It is a selected outcome of normalized preparations, a
unitary permutation controlled by an ancilla and projective tests.
Their unselected outcomes complete the instrument. The successful
operator is (5) by linearity, tensored with identity on every spectator.
Thus for successive compiled matrices the scalar factors multiply and
the matrices multiply in order. The adjoint can be compiled with the
same denominator by interchanging the ends. For a product matrix the
entry sum factors, so the scale agrees with parallel implementation.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove the resource count, scale and branch
probability by the Born rule. In particular a unitary in dimension $d$
has $L\le d\sqrt d$ by column Cauchy–Schwarz and hence success at
least $d^{-5}$. A known identity can instead use the bare wire at
unit probability.

## Sources

The [laboratory protocol, proposal p. 3](../../../../proposal/programme/03.tex)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 motivates coherent exchanges.
All process and synthesis arguments here are finite matrix derivations.

## Open scope

One branch as a channel forgets global phase. A coherent sum of
separately supplied boxes needs a relative phase reference and matched
environment records. The control in P02.8 supplies relative phases
within its own construction. Compiling a whole matrix product in one
bank can avoid success loss at intermediate cuts but does not expose
those cuts to intervening operations.

## Diagnostics

A trace-correct table with a negative two-by-two principal minor of
$J_\Phi$ fails P02.7. A branch followed by its adjoint gives the
positive operator $A^*A$ with the two factors from (5). Treating either
factor as one changes an observable success frequency.
