# Can the reconstructed cut live on the exchange wires?

**P06.16 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
Proposed P06.exchange@1, an implementation of the output of
P06.matrix@1 on a coherent laboratory. The same operations work for any
finite family of matrix diagrams. Which matrices act on the cut is
settled independently by [P06.15](synthesis.md#synthesis-theorem).

## Resources and comparison

**Inputs.** Let $D=2^b$ pad every *individual* primitive port in a
finite diagram. Supply fresh copies of two reproducibly distinguishable
orthogonal rays $u,v$ in the same laboratory, and coherent controlled
wire permutations. Fixed roles $u,v$ can be selected in one measurement
setting. No phase convention between their vectors and no individual
laboratory basis gate is supplied. Allow clean finite control bits,
reversible finite control logic, Hadamards, sign and $i$ phases,
computational heralds and inverses of coherent gates. In the **exact
scalar option** additionally allow controlled preparation and reversal
of one-qubit rotations with specified algebraic entries. This option
is a stronger gate set. The finite gate approximation in P06.17 will
omit it.

Use $2D$ laboratory slots per port in $D$ ordered pairs. Let $w_l$
denote the tensor with $v$ at slot $l$ and $u$ elsewhere. Encode
a direction $j$ by
$$
             c_j=(w_{2j}-w_{2j+1})/\sqrt2,\qquad 0\le j<D.
$$
Use the first $N_C$ directions for $K_C$ and spaces of tensor products
for multiple ports. A dimension-zero object has no unit input. The
preparation of a bank and subsequent computation are distinct costs.

**Output.** The exchange code has a reversible label transfer and a
basis initialization with probability $1/2$. Given a finite matrix
$A$ of P06.15 on one or several such ports, there is a heralded
action $\lambda A$ for any specified positive real algebraic
$\lambda$ with $\lambda\sum_{ij}|A_{ij}|\le1$ under the exact
scalar option. Leading and trailing unitary label transfers need no
conditioning. Success on a unit input is
$\lambda^2\|(A\otimes I)\psi\|^2$, including references. A square
unitary has an exact deterministic implementation on a prepared code
with the same extra scalar option. The open pairing is recovered
by vectorizing the compiled maps. Tensor of these operations refers to
the displayed diagram, without yet asserting a realization of all
extra algebraic cycles on products.

**Depends.** The gate proof has no external premise beyond the explicit
controls. Application uses proposed P06.15 at 7a78984 ⟨1⟩1–7 and
P06.11 at 2319112 ⟨1⟩8. The unitary amplification argument is proved
below. No P01, P05 or P08 theorem is an input.

## Exchange theorem

**⟨1⟩1.** The $c_j$ are orthonormal, their relative phases invariant
under rephasing of the prepared rays, and the code can be initialized
in $c_0$ with probability $1/2$.

**Proof.** Distinct $w_l$ are orthogonal since $u\perp v$.
Every term has $2D-1$ copies of the first role and one of the
second. Rephase any individual source copy in the preparation batch
and every routed term receives the same phase. From $w_0$, control
the first-pair swap between two Hadamards on one bit initially zero
and herald one. The unnormalized vector is
$(w_0-w_1)/2=c_0/\sqrt2$. On success no label-dependent record
remains. Permuting pairs transports $c_0$ to $c_j$.

**⟨1⟩2.** A unitary transfer acts by
$$
               c_j\otimes|0^b\rangle\longmapsto
               c_0\otimes|j\rangle
$$
on the full code with no measurement of $j$.

**Proof.** For bit $l$, multiply the within-pair swaps on the set
of indices with that bit one. Each $c_j$ is an eigenvector with
sign $(-1)^{j_l}$, since a swap acts on its antisymmetric pair
by minus one and on equal pairs by one. Apply the corresponding
controlled permutation between Hadamards on bit $l$. That bit is
now $j_l$ with $c_j$ unchanged. After the $b$ bits, exchange
pair $j$ with pair zero controlled by the extracted label, preserving
the order within each pair. The bank is $c_0$ independently of
the label. Invert all operations for the reverse transfer. The
basis equations extend linearly with any reference system.

**⟨1⟩3.** A finite sum $A=\sum a_{ij}|i\rangle\langle j|$ with
algebraic entries can be implemented with the asserted success block.

**Proof.** Transfer the labels by step 2. Pad input and output controls
into one common dimension and extend by zero. The same construction
uses tuple labels on tensor products. Any extra output banks are
initialized in $c_0$ before the operation.

> **⟨2⟩1.** Prepare an index in a superposition with amplitude
> $\sqrt{\lambda|a_{ij}|}$ for each nonzero entry and
> $\sqrt{1-\lambda\sum|a_{ij}|}$ for one unused label.
>
> **Proof.** All numbers are algebraic by the input promise and the
> bound makes their squared sum one. Split the weights by successive
> binary prefixes. At a positive parent weight $w$, rotate a fresh
> bit to amplitudes $\sqrt{w_0/w},\sqrt{w_1/w}$ for the two child
> weights. At zero weight use the identity. Multiplication along
> each path gives the requested amplitude. This uses precisely the
> extra scalar option.
>
> **⟨2⟩2.** Controlled by each nonzero index, return an initially
> zero flag to zero only on input label $j$, taking that label to
> $i$ with phase $a_{ij}/|a_{ij}|$.
>
> **Proof.** Flip the flag on all other labels, apply a permutation
> taking $j$ to $i$, and apply the phase on the valid component.
> This extends unitarily on the whole control by reversible comparisons
> and controlled phases. A phase $z$ is the action of
> $\operatorname{diag}(z,\bar z)$ on a clean zero bit in the exact
> scalar option. On the unused index flip the flag. All
> scratch is uncomputed with the recorded index held fixed.
>
> **⟨2⟩3.** Invert index preparation and project on zero flag and
> zero index.
>
> **Proof.** The successful amplitude per entry is
> $\lambda|a_{ij}|\,a_{ij}/|a_{ij}|$ on its indicated transition.
> All failed components have orthogonal flag. The successful action
> is their coherent sum $\lambda A$.
>
> **⟨2⟩QED.** Undo label transfer on the target. For a fixed finite
> coherent list include every branch in the same control and pad to
> one common $\lambda$. The successful work and unused banks are
> independent of the chosen transition. A zero matrix needs only
> an always-failing flag.

**⟨1⟩4.** For the unitary circuit $W$ before its final projection
in step 3, the adjoint successful block is realized by $W^*$ with
boundary roles reversed. Sequential composition and tensor with
separate flags multiply the amplitude weights.

**Proof.** If the embeddings of clean workspaces are $J_{\rm in}$
and $J_{\rm out}$, then
$(J_{\rm out}^* W J_{\rm in})^*=J_{\rm in}^* W^* J_{\rm out}$.
In a sequential composition a joint success projects the intermediate
work to clean states. The next circuit acts on no earlier flag, so
the product is $\lambda_2\lambda_1 A_2 A_1$.
Separate work in parallel gives the tensor product of the compressed
operators. The success probability of either composite is the squared
norm of its compressed output, including its prefactors. It need not
equal a product of the success probabilities on unrelated inputs.

**⟨1⟩5.** Let $U$ be square unitary, extending by identity on any
padded directions. In step 3 take
$\lambda=\sin(\pi/(4a+2))$ for an integer $a\ge1$ large enough for
the bound. The successful action can be made deterministic, with
$2a+1$ uses of $W$ or its inverse.

**Proof.** This $\lambda$ is algebraic, since the corresponding
exponential has finite order. A sufficient $a$ follows from
$\sin t\le t$ and $\pi<4$. The scalar is the smallest positive
sine among the $(8a+4)$-th roots of unity. This is a control parameter
independent of the spectrum of the input. Let $P$ project onto the clean control
workspace, with the data register unrestricted. Put
$G=(2WPW^*-I)(I-2P)$.

> **⟨2⟩1.** For a unit clean input $x$, write $y=Ux$ with clean
> work and $Wx=\sin\theta\,y+\cos\theta\,z$, with $z\perp P$
> a unit vector and $\theta=\pi/(4a+2)$.
>
> **Proof.** This is the compression identity $PWP=\lambda U$
> on the clean subspace. The other component has norm $\cos\theta$.
>
> **⟨2⟩2.** On the plane with ordered basis $y,z$, the projection
> $WPW^*$ is the line projection onto $Wx$.
>
> **Proof.** For clean $x'\perp x$ the vector $Wx'$ is orthogonal
> to both $Wx$ and $y$, the latter by the compressed formula and
> unitarity of $U$. It is therefore orthogonal to $z$ too.
>
> **⟨2⟩3.** The action of $G$ takes
> $(\sin t,\cos t)$ to $(\sin(t+2\theta),\cos(t+2\theta))$.
>
> **Proof.** The rightmost reflection negates the first component.
> The other reflects across the line of angle $\theta$ from the
> second axis by ⟨2⟩2. The resulting angle is $2\theta-(-t)$.
>
> **⟨2⟩QED.** $G^a Wx=y$ since
> $(2a+1)\theta=\pi/2$. Both reflections use only the workspace
> equality test, its sign and conjugation by the already compiled $W$.
> No success measurement is needed. This is exact on the entire
> unitary code, including references. It applies to $U_C$ of P06.15.

**⟨1⟩6.** The compiled open histories have a marked pairing equal to
P06.9 on the middle arrows.

**Proof.** For $N=\dim K_C>0$ prepare
$N^{-1/2}\sum_{j=0}^{N-1} |j\rangle\otimes|\bar j\rangle$
in the label and conjugate label registers by the binary preparation
of step 3. Apply the successful block to the first register. Its
unnormalized output is $\lambda\,\operatorname{vec}(A)/\sqrt N$,
where $\operatorname{vec}(A)=\sum_j A|j\rangle\otimes|\bar j\rangle$.
Thus the interference of two successful branches reads
$\lambda_A\lambda_B\operatorname{Tr}(A^*B)/N$.
By P06.11 ⟨1⟩8 the ordinary trace equals $\tau$, namely minus
the original middle categorical reading. Recalibration $V_C,V_D$
acts by $V_D\otimes\bar V_C$ on the vectorized output because
the paired vector is invariant under $V_C\otimes\bar V_C$.
This verifies the sign and the degree of the normalization on every
open pair. The zero-source case has only the zero arrow.

**⟨1⟩QED.** Steps 1–2 place the synthesized labels on actual exchange
wires. Steps 3–4 implement all finite amplitude diagrams including
composition and reflection. Step 5 gives deterministic unitary
evolution after preparation. Step 6 identifies the operational form
with its precisely rescaled Hilbert reading.

## Limits and failure tests

The explicit field-independent hardware uses one $v$ and $2D-1$
copies of $u$ per attempted bank, one herald at initialization,
then a reversible controlled exchange per extracted bit and a controlled
pair routing. For $h$ freshly initialized banks, simultaneous first
success has probability $2^{-h}$. One can store the successful banks.
The logical transfer costs no further heralding. An exact unitary may
require many reversible controlled rotations. These are control gates
compiled after open reconstruction, not new arithmetic observables.

Without two orthogonal rays the norm and orthogonality argument of
step 1 no longer applies. Discarding the input-dependent flag before
recombination in step 3 destroys the stated amplitude sum. A bare integer intersection can exceed one and
is never interpreted here as a success probability. The theorem
does not identify the pre-quotient histories with primitive quantum
states one by one.
