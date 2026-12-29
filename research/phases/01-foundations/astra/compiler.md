# Can the measured moves actually be run using only copies and exchange?

**P01.9 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An implementation claim for `P01.pairs@1`. The accepted source of
coherence here is the ability to control wire permutations by a finite
ancilla and herald a specified ancilla state. No gate on the laboratory
wire is supplied other than wire permutations. No projection onto an
unknown preparation, shared basis or phase reference is required.

## Exchange compiler theorem

**Inputs.** An anonymous pointer family with equal-pair rays passing
P01.7, reusable as independent copies. Take a nonempty finite set $F$ of
pointers, an injection $\pi:F\to P$, and a finite set $K$ containing
$F\cup\pi(F)$, with $N=|K|\ge3$. The choice of $\pi$ is classical
postprocessing of the record tests when compiling a measured move.
Allow exact coherent control of finite permutations on identical
laboratory wires and finite control preparation and postselection,
independent of their basis. A use of the circuit takes one unknown
wire supported on the span of $F$, possibly entangled with a reference.

**Output.** Using $N$ pointer copies, $N$ equal-pair copies, a control
of size $|F|$ and two signed permutation sums of size $N!$ each, the
successful operation is
$$
          |p\rangle\longmapsto
          \lambda |{\pi(p)}\rangle,\qquad
          \lambda=\frac{2^{-N/2}}{|F|\,N!} .                         \tag{18}
$$
This is in the calibration determined by the pair rays, with one common
normalized environment independent of the input and of $\pi$ for fixed
$F,K$ and fixed preparation batch. The success probability for any unit
input in the promised subspace is $2^{-N}/(|F|^2(N!)^2)$. The circuit
also implements a controlled choice among injections with the same
$F,K$ at this weight. For arithmetic groups this compiles the entire
P01.1 alphabet on finite devices and every specified finite history
on infinite devices. A singleton device needs no gate.

**Depends.** P01.7 v1 at `c43395a`, ⟨1⟩2–⟨1⟩3, for the
simultaneous phase calibration. Only the arithmetic application uses
P01.8 v1 at `299d031`, ⟨1⟩3–⟨1⟩6, P01.10 v1 at
`307acf3`, ⟨1⟩3, and P01.1 v1 at `28371cc`, (1).

**⟨1⟩1.** On $N$ wires with local support in the span of $K$, the
heralded signed average
$$
     A_N=\frac1{N!}\sum_{\rho\in S_N}\operatorname{sgn}(\rho) U_\rho
$$
sends an ordered product of vectors with column matrix $V$ in the
ordered basis $K$ to $\det(V)\Delta/\sqrt{N!}$, with $\Delta$ one
fixed unit vector.

**Proof.** Prepare the normalized uniform control on the $N!$ permutations,
apply their controlled wire permutations, and herald the normalized
control with the sign coefficients. This gives the stated average.
A repeated pointer in a basis tensor kills the average by pairing
permutations which swap the repeated slots. For the tensor in the
chosen order the signed sum has $N!$ orthogonal terms. Set $\Delta$
to that sum divided by $\sqrt{N!}$. Reordering the input changes the
sign accordingly. Multilinear expansion is precisely the determinant.
No dimension beyond the finite span occurs in this calculation.

**⟨1⟩2.** Fix an ordering of $K$ and draw a simple cycle on these $N$
indices. Prepare exactly one copy of each pointer and one copy of
$S_{ab}$ for each of the $N$ edges $\{a,b\}$ of this cycle.

**Proof.** These copies are available by P01.7. In its common convention
the edge vector is $(|a\rangle+|b\rangle)/\sqrt2$. Arbitrary phases
of the individual copies will multiply to a common scalar because
every branch below routes each of the same $2N$ copies exactly once.
No branch conditionally prepares a different ray.

**⟨1⟩3.** For a fixed label $p\in F$ let $q=\pi(p)$. A permutation
routes the input $x$ and those $2N$ copies to output $|q\rangle$
and two ordered banks with determinants $x_p/\sqrt2$ and
$2^{-(N-1)/2}$, where $x_p=\langle p|x\rangle$.

**Proof.** Distinguish the fixed and moving cases only to select one
edge $\{a,b\}$ with $a,b\ne p$.

> **⟨2⟩1.** The edge can be chosen with $a=q$ when $q\ne p$.
>
> **Proof.** A cycle of length at least three has two different
> neighbors of $q$. At least one is different from $p$. When $q=p$,
> deleting vertex $p$ leaves an edge, so choose either ordering of
> any such edge.
>
> **⟨2⟩2.** Reserve the pointer at $q$ for the output. In bank one
> place $x$ in slot $p$, the edge ray $S_{ab}$ in slot $a$, and each
> remaining indexed pointer in its own slot except at these two slots.
> Its determinant is $x_p/\sqrt2$.
>
> **Proof.** The output pointer is not used since $q$ is either $p$
> or $a$. The vector in slot $b$ is $|b\rangle$. Subtract that
> column divided by $\sqrt2$ from column $a$. The latter becomes
> $|a\rangle/\sqrt2$. Expanding in slot $p$ gives the determinant
> with positive sign.
>
> **⟨2⟩3.** For bank two use the one unused pointer $h$ and the
> remaining $N-1$ edge rays. Its determinant in the specified order
> can be made $2^{-(N-1)/2}$.
>
> **Proof.** The unused pointer is $p$ if $q\ne p$ and $a$ if
> $q=p$. The remaining edges form a path on $K$. Root it at $h$.
> Put $|h\rangle$ in slot $h$ and the edge to its parent in each
> other vertex's slot. Order rows and columns simultaneously by
> distance from $h$. This leaves the determinant unchanged and gives
> a triangular matrix with diagonal $1$ at $h$ and $1/\sqrt2$
> elsewhere.
>
> **⟨2⟩QED.** The routing is a permutation of all $2N+1$ wires
> by the inventory in ⟨2⟩2–⟨2⟩3. Both signs are fixed in the
> original ordering. The input state has not been measured.

**⟨1⟩4.** Applying the signed tests to both banks and coherently
averaging the routing over $p\in F$ produces (18) with environment
$\Delta\otimes\Delta$.

**Proof.** Prepare the normalized uniform label control and condition
the permutation of ⟨1⟩3 on it. By ⟨1⟩1 each branch produces
$2^{-N/2} x_p |{\pi(p)}\rangle\otimes\Delta\otimes\Delta/N!$.
Herald the same uniform control, multiplying each term by $1/|F|$
and summing. The global batch phase in ⟨1⟩2 is independent of every
routing and can be absorbed in the common environment. Orthogonality
of the output labels for distinct $p$ gives squared norm $|\lambda|^2$
on every unit input. The formula is linear on the whole promised span,
so tensoring with the identity proves the reference assertion and
coherently varying the routing proves the controlled version.

**⟨1⟩5.** These are gates for the operational reconstruction with
explicit composition weights.

**Proof.** Choose any temporary frame and origin of each recovered
torsor. In its coordinates the action of $P(a)$ by left multiplication
in (10) of P01.8 is $X_a$ of P01.1. The permutation
$(x,y,z)\mapsto(y,x,xy-z)$ is the required $J$ and is computed by
the recovered lookups. A received control is the scalar response of
P01.10 (12), then a local displacement. Apply ⟨1⟩4 to each selected
permutation or inverse. For finite nonzero $A$, $|H(A)|\ge 8$, so
the size condition always holds after padding. For the zero ring the
wire is one dimensional and both moves are identities. On an infinite
wire any finite list of word histories from finitely many basis inputs
visits finitely many pointers. At each step take the union of possible
inputs for $F$, include all possible outputs in $K$, and pad within
the pointer set. This implements the indicated restrictions exactly.
A product of gates has amplitude factor $\prod_j\lambda_j$ and
success factor $\prod_j|\lambda_j|^2$ for the unitary branches, with
independent successful environments. For coherent alternatives include
the identity where a shorter branch idles so the ordered batches and
factors agree. Further postselection of an independent closure carries
its own Born weight.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩4 implement (18) with a common environment,
using only the stated resources. Step ⟨1⟩5 supplies the arithmetic
adapter, finite restrictions and all normalization factors.

## Boundary and use

**Test.** Sending two different input pointers to the same output
breaks the norm computation in ⟨1⟩4. Their antisymmetric superposition
would be killed. A permutation followed by its inverse returns the
original ray with the product of the two success weights, not with
unit probability. Comparisons in P01.4 and P01.11 are indexed translations
of probes, not assertions of reversible motion for an arbitrary ring
homomorphism.

**Sources.** Direct determinant calculation and the named local proofs.
The construction is a sufficiency bound. It makes no claim to the best
possible success probability or gate count.

**Open.** Infinite supports outside the stated finite subspaces have no
such exact implementation here. The cost in (18) can be very small.
The coherent auxiliary control is additional to mere access to readings.
