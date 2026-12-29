# How can a cochain act as a phase?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Finite operational part of P10.descent@1. Inner products are linear in
the second slot. This study has no arithmetic theorem as input.

## Operational definition

The same rules apply at every size. Use finite registers with an
orthogonal copyable alphabet, reversible Boolean computation, fresh
zeros, tensor, permutations, inverse circuits, a path qubit, a
coherently controlled version of the reversible computation, the
positive complex orientation of the two quadratures, and for each
integer size $r\ge1$ a standard normalized cyclic Fourier transform
$$
 F_r|a\rangle=r^{-1/2}\sum_{j=0}^{r-1}e^{2\pi i a j/r}|j\rangle
$$
and its adjoint. The integers of an arithmetic instance may determine
sizes. The transform and the choice of column below are fixed before
an instance. All registers and diagrams here are finite dimensional.

An addressable finite function table is a classical input, with
unambiguous equality of its symbols. Query it reversibly by xor into
a binary target. This can be compiled by one equality control per
address and a bit flip per set output bit. A known injection on a
promised subset can be evaluated into a fresh register this way and
its inverse table used to zero its old label on that subset. Lists and
changes of enumeration in the construction below can use exhaustive
enumeration. This specifies a finite resource bound by the displayed
register sizes and table domains. It makes no efficiency claim.

An admissible recalibration simultaneously conjugates all operations,
states, record comparisons and effects on each wire, including every
use of a controlled operation, by a unitary. A change of table labels
must preserve the marked operations and roles. Coordinates may change,
including phases of basis vectors. An independently rephased *controlled
branch* is a different operation. Control of a channel given only as
an unpointed unitary conjugation is not assumed possible.

## P10.3 · Orbit interferometer

**Inputs.** A finite additive abelian group $C$ by operations, a
homomorphism $\partial:A\to C$ of finite abelian groups, a calibrating
element $D\in C$, an integer $n\ge1$ and variable entries whose sum in
$C$ is $c$. They are allowed to be separate input wires. Put
$B=\partial A$. Check that $nD\in B$ and $jD\notin B$ for $0<j<n$.
Write $L=B+\langle D\rangle$. No supplied coset index of $c$ is
allowed. Use the operational definition above.

**Output.** A success-one comparison with reading
$$
 W(c)=
 \begin{cases}
  e^{2\pi i j/n}& c\in jD+B,\\
  0& c\notin L .
 \end{cases}
$$
Within $L$ this recovers precisely $c\bmod B$. For $c\notin L$ the
zero is a rejection signal, with no phase interpretation. The open
controlled operation on the prepared line for a valid input is
$\operatorname{diag}(1,W(c))$. The span of *all* translates of the
uniform state of $B$ realizes the full regular representation of
$C/B$, including the cosets rejected by this particular line.

**Laws.** Unit and products are identity and addition, dagger is
negation. Parallel valid comparisons under one common control give
multiplication of phases. Replacing entries by any others with the same
class preserves the controlled action on the code. Simultaneous gauge
changes preserve the closed readings. The result is exact for ideal
gates. Dependencies are the definitions above only.

**⟨1⟩1.** There is an isometry from the register of $C/B$ into
$\ell^2(C)$ intertwining translations.

**Proof.** Map $[y]$ to $|[y]\rangle=|B|^{-1/2}\sum_{b\in B}|y+b\rangle$.
Changing representative permutes the sum. Distinct cosets have
disjoint support and each sum has norm one. The unitary
$T_a|z\rangle=|z+a\rangle$ sends the sum to $|[y+a]\rangle$.

**⟨1⟩2.** The state
$$
 |\psi\rangle=(n|B|)^{-1/2}
 \sum_{j=0}^{n-1}\sum_{b\in B}e^{-2\pi i j/n}|jD+b\rangle
$$
can be prepared independently of the variable entries.

**Proof.** Enumerate $A$ and retain each distinct value of $\partial$
once, obtaining $B$. Check the order conditions in the inputs.

> **⟨2⟩1.** The map $(j,b)\mapsto jD+b$ is a bijection from the
> displayed index set onto $L$.
>
> **Proof.** Reducing an integer modulo $n$ changes its multiple of
> $D$ by a member of $B$. Equality of two images puts the difference
> of their multiples in $B$, forcing the two indices equal by the order
> test and then equality of the two $b$'s.
>
> **⟨2⟩2.** The register of the index pair can be erased coherently.
>
> **Proof.** Start in $F_n^\dagger|1\bmod n\rangle$ and
> $F_{|B|}|0\rangle$ in the enumeration of $B$. Evaluate the bijection
> of ⟨2⟩1, then erase the pair by its inverse on $L$, as in the
> operational definition. This inverse is used only on the prepared
> reference before any variable entry acts.
>
> **⟨2⟩QED.** The coefficients of the output in ⟨2⟩2 are exactly
> those displayed, including at $n=1$. The inverse table has no input
> dependence on $c$.

**⟨1⟩3.** For $c\in jD+B$, $T_c\psi=e^{2\pi i j/n}\psi$. Otherwise
$T_c\psi$ is orthogonal to $\psi$.

**Proof.** In the first case ⟨1⟩1 shifts the coset index in ⟨1⟩2
by $j\bmod n$. Reindexing multiplies its coefficient by the displayed
root. In the other case $c+L$ is disjoint from $L$.

**⟨1⟩4.** A closed experiment reads the real and imaginary parts of
$\langle\psi,T_c\psi\rangle$.

**Proof.** On branch $1$ translate successively by the separate
entries. The group law gives $T_c$ by the explicit permutation, so
the joint state from the positive superposition of paths is
$(|0\rangle\psi+|1\rangle T_c\psi)/\sqrt2$. Direct multiplication by
the Pauli $X$ and $Y$ matrices, $Y|0\rangle=i|1\rangle$, gives the two
parts in expectation on fresh runs. Each $+1$ probability is one
half of one plus the corresponding part. No conditioning occurs.

**⟨1⟩5.** The open operations have the stated laws.

**Proof.** $T_0=1$, $T_aT_b=T_{a+b}$ and $T_a^\dagger=T_{-a}$ by
evaluation on each basis vector. On ⟨1⟩1 every member of $B$ acts
identically. On the prepared line ⟨1⟩3 gives the controlled diagonal
and tensoring the translated states multiplies eigenvalues. In a
simultaneous recalibration adjacent basis changes cancel on all
internal wires. The two boundary changes cancel against preparation
and effect. The coefficient sum over $B$ in ⟨1⟩2 is unchanged by
its reordering.

**⟨1⟩QED.** Combine ⟨1⟩1–5. The roots for $0\le j<n$ are distinct,
so exactly the stated quotient survives on valid inputs. The zero
outside $L$ need not multiply under composition there. The whole code
of ⟨1⟩1 retains composition on every input.

## P10.4 · Refinement and phase reference

**Inputs.** Two valid presentations of P10.3 (this file, v1, steps
⟨1⟩1–5), with orders $n\mid n'$ and a specified map of valid quotient
groups taking $[D]\mapsto r[D']$ for $r=n'/n$. It is a hypothesis
that a coarse class and its refinement are related by this map. Use the
same control and Fourier orientation.

**Output.** There are functorial isometries on the valid regular codes
and, separately, on the prepared lines. They intertwine translations,
adjoints of translations and controlled versions. The former need not
carry the latter to one another. Forgetting the controlled reference
removes all scalar information from the *single-line channel*. For
an input given only as a unitary channel on a larger register, its
controlled cross reading is undetermined by an arbitrary unit phase.
Forgetting complex orientation identifies a reading with its conjugate
when complex conjugation is an allowed simultaneous gauge.

**⟨1⟩1.** On the regular codes send $|[jD]\rangle$ to $|[rjD']\rangle$.

**Proof.** The images are distinct orthonormal cosets by P10.3,
⟨1⟩1. Translation changes $j$ by addition, which commutes with
multiplication by $r$ including for the inverse shifts. The control
acts identically on the path-$0$ branch. Identity factors are $1$ and
successive integer ratios multiply to the direct ratio.

**⟨1⟩2.** On lines the isometry $\psi\mapsto\psi'$ has the same
intertwining and composition properties.

**Proof.** For corresponding classes,
$e^{2\pi i rj/n'}=e^{2\pi i j/n}$. Use P10.3, ⟨1⟩3 and ⟨1⟩5. Unit
vectors are sent to the designated unit vectors at each stage. For
$r>1$, the map of ⟨1⟩1 has support only on cosets indexed by multiples
of $r$, whereas $\psi'$ has support on every valid coset.

**⟨1⟩3.** On a single line all the valid channels coincide.

**Proof.** Conjugating a density matrix by a unit scalar leaves it
fixed. Even on the whole register $T$ and $zT$, $|z|=1$, give the
same conjugation and controlled cross terms differing by $z$.
Conversely equal unitary conjugations imply that the quotient
unitary commutes with all matrix units, hence is scalar by its entries.

**⟨1⟩4.** Simultaneous conjugation of coefficients conjugates the
reading.

**Proof.** Conjugate the inner product in P10.3, ⟨1⟩4. The permutation
matrices stay real. Reversing the $Y$ orientation hides that difference.

**⟨1⟩QED.** Steps ⟨1⟩1–2 furnish the two distinct adapters. Steps
⟨1⟩3–4 identify what the corresponding weaker descriptions lose.

## Diagnostics and limits

A known order-three input $D$ and its inverse must yield opposite
imaginary parts. They have identical one-line conjugation channels.
The path phase for $D$ followed by $-D$ must be $1$. A rejected $c$
and $-c$ also compose to the identity, even though their individual
overlaps vanish. A successful experiment is not a universal algorithm
for exact decisions from finitely many noisy samples. Distinguishing
unknown inputs, supplying coherent tables and identifying arithmetic
presentations remain separate obligations.
