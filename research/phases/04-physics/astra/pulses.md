# Can exchanges implement a prescribed physical instrument in a fixed frame?

## P04.20 · Exact heralded conversion with arbitrarily high success · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, local compiler for a specified `Apparatus.process` or `RingModel.instrument`.

**Inputs.** (Ports) P04.19's dephased coordinate and unbiased settings, accurate reusable tokens, and both destructive readouts. (Control) Ordinary finite visible quantum controls with arbitrary specified local unitary matrices, measurements, phase angles and classical feed-forward. On physical registers use only controlled exchanges of like registers, preparations, routing along supplied wires and the named projective measurements. Do not assume a gate indexed by the recovered map. (Target) A finite instrument with explicitly known branch Kraus matrices in the port frames and declared joint action on any coherent control. They obey $\sum_{\alpha,j}A_{\alpha j}^\dagger A_{\alpha j}=1$ including any intrinsic failure. For a trace deficit one may add its positive square root as a failure branch with output in a separate space. A mere list of branch probabilities does not give relative phases between coherently controlled alternatives.

**Output.** For a port of size $q\ge2$ choose $T\ge2$ an integer. In either direction one can transfer between the physical port and its visible coordinate representation by an exact success operation, up to a common phase at the channel level, of probability
\[
  p(q,T)=\cos^{2T(q-1)}\!\left(\frac{\pi}{2T}\right)
  \ \ge\ 1-\frac{(q-1)\pi^2}{4T}.
\]
The transfer uses $qT$ fresh one-token programs and $O(qT)$ controlled exchanges and readouts, plus the writing bank of P04.19 on the outward direction. A single program slot can be reused after measurement. Control dimensions for a single port are bounded in terms of $q$ independently of $T$, with a classical gate schedule. At $q=1$ the port is trivial.

For a finite product of ports, the compiled success part of the target instrument is exactly $P\Phi_\alpha$ on each branch, where $P$ is the product of the port transfer probabilities over *all* conversions. The external failure can be reported separately and replaced by a fixed flag state. The unconditioned reference trace error against the ideal instrument with that flag unused is exactly $1-P$. Thus bounded-size local instruments can be implemented with error $\epsilon$ and exact successful action at cost $O(1/\epsilon)$ extra copies and exchanges, with constants dependent on the dimensions. A balanced phase sign on even $q$ has this optimal scaling and the exact displayed probability for $qT$ pulses in the postselected rank-one pulse class defined below. No optimality across arbitrary exchange protocols is claimed.

**Arrows and laws.** These are operations on states including flags. Effects pull back through their adjoints. Tensor products and serial conversions multiply $P$. The whole instrument on a matched wire can alternatively be compiled at once to avoid the two intermediate conversions, provided there is no intervention at that wire. Conditional success and unconditional probability remain distinct. If a geometric label admits multiple gauges, the entire instrument or its measured statistic must transform covariantly under those gauges for an intrinsic prediction.

**Depends.** Local proofs P04.19 [⟨1⟩1–5](writer.md#proof) at `55043f6` and P04.12 [⟨1⟩4,7](recovery.md#proof) at `de35bd0`. The target instrument and visible controls are hypotheses. No theorem about their availability from an absolute site is assumed. The construction is compatible with the exchange-access definition of [P02's process study](../../02-rings/astra/05-process.md) at `f10cf81` on the common finite domain, including calibrated control operations.

### Proof

**⟨1⟩1.** A program ray $|x\rangle$ and a controlled partial swap implement a successful instantaneous diagonal operator with an explicit complementary instrument.

**Proof.** Write $S$ for the swap of the unknown physical data with that program. For visible basis index $m$, fix a sign $s_x(m)$ and apply $\exp(i\theta s_x(m)S)$. This requires only controlled swaps and visible gates. Indeed a Hadamard, a controlled swap and a Hadamard on a fresh qubit coherently record the eigenvalue $\pm1$ of $S$ since $S^2=1=S^\dagger S$. Apply the corresponding visible phase and reverse the recording. Measure the program in its own coordinate basis; the data operators conditioned on $m$ and the program outcome are
\[
 K_x=\cos\theta\,1+i s_x(m)\sin\theta\,P_x,\qquad
 K_y=i s_x(m)\sin\theta\,|x\rangle\langle y|\quad(y\ne x).
\]
These follow by contracting $\cos\theta\,1+i s_x(m)\sin\theta\,S$. Each operator is block diagonal in $m$. The common input and measured program phases affect a fixed outcome by only a common phase. The effects sum to identity because $K_x^\dagger K_x=\cos^2\theta\,1+\sin^2\theta\,P_x$ and the other outcomes sum to $\sin^2\theta(1-P_x)$. Use $x$ as the only continued outcome.

**⟨1⟩2.** A full sweep through $x=1,\ldots,q$, repeated $T$ times, implements any desired binary phase table $s_y(m)$ with the stated success.

**Proof.** These indices enumerate the coordinate names including the chosen origin. On datum $y$, one sweep has amplitude
$\cos^{q-1}\theta\ \exp(i\theta s_y(m))$.
Set $\theta=\pi/(2T)$. The repeated phase is $i\,s_y(m)$, and the common success probability is $p(q,T)$ even on arbitrary superpositions and references. Use $1-(1-u)^k\le ku$ with $u=\sin^2\theta\le\theta^2$ and $k=T(q-1)$ for the failure estimate. The control signs can depend coherently on $m$. The fixed angle must be physically synthesized, with imperfections charged below.

**⟨1⟩3.** The same sweep rule transfers in either direction.

**Proof.** Take $r=\lceil\log_2 q\rceil$ and the naming $b$ of P04.19.

> **⟨2⟩1.** For input from a port, start the $r$ visible bits at zero. Apply a Hadamard on each, use ⟨1⟩2 with $s_y(m)=(-1)^{m\cdot b(y)}$, then repeat the Hadamards.
>
> **Proof.** Binary character orthogonality leaves $|b(y)\rangle$ in the control for every coordinate $|y\rangle$, with a common success amplitude. Measure the physical port in $F$. The result $z$ multiplies the visible amplitude by $\overline{h_z(y)}/\sqrt q$, in the naming of P04.19. Correct that visible phase. All $z$ are usable and uniform, with no remaining which-coordinate information outside the visible output.
>
> **⟨2⟩2.** For output to the port, use the deterministic recorded writer of P04.19 ⟨1⟩1–3 followed by ⟨1⟩2 with the reported classical sign pattern.
>
> **Proof.** The new pattern squares the previous pattern to one, with common amplitude $i\sqrt{p(q,T)}$. This is a fixed-frame transfer on success. A zero byproduct can use the same sweep to keep the success law uniform.
>
> **⟨2⟩QED.** The two procedures transfer an unknown vector without issuing a copy of it. Linearity retains all external references. The uncontrolled common phase is irrelevant for channels; coherent bypasses need their own phase convention.

**⟨1⟩4.** The instrument compiler gives the stated probabilities, costs and laws.

**Proof.** Convert all physical inputs by ⟨1⟩3 / ⟨2⟩1. On the visible register form the isometry $u\mapsto\sum_{\alpha,j}A_{\alpha j}u\otimes|\alpha,j\rangle$. It is isometric by the input completeness law. Pad to a unitary on visible registers, record $\alpha$, and discard $j$ only where the target specifies this. Use a common output type for all branches, padding and retaining flags when needed, and convert the required output ports by ⟨1⟩3 / ⟨2⟩2. The same schedule on each branch makes $P$ common. Every successful conversion acts as its intended channel times its scalar probability even on arbitrary spectators. Thus serial and parallel success weights multiply. A conversion failure can terminate with a fresh orthogonal flag, including the first failed location if desired. On the input space the summed external failure effect is $(1-P)1$. Merging these failures into one fixed output gives reference trace distance exactly $1-P$ by orthogonality of flags. On success the probabilities are $P\operatorname{Tr}\Phi_\alpha(\rho)$ and the conditional outputs agree when that probability is positive.

**⟨1⟩5.** The compiler is local under the stated port controls, with an explicit error budget.

**Proof.** For conversions indexed by $j$ the total failure is at most $\sum_j(q_j-1)\pi^2/(4T_j)$. Use this bound for the target $\epsilon$. For a fixed number of bounded-size ports this costs $O(1/\epsilon)$ pulses. Besides them, count the visible synthesis of the given isometry, the P04.19 banks, classical control records and any routing. A path of length $l$ costs $O(l)$ nearest-neighbour swaps per bounded register. A bounded-size, bounded-diameter instrument needs only bounded workspace when programs are replenished sequentially. Every specified finite unitary has a Hermitian logarithm with norm at most $\pi$ for a unit-duration realization. There is no assumption of fixed angular precision when $T_j$ increases.

> **⟨2⟩1.** If the whole flagged implementation differs from the intended flagged output by reference trace error at most $\gamma$, the unconditional target error is at most $1-P+\gamma$.
>
> **Proof.** Use ⟨1⟩4 and the triangle inequality. Each physical gate's reference error contributes at most itself to $\gamma$ by P04.12 ⟨1⟩4,7 on the full control and spectator registers. An angular error $\alpha$ in one exponential in ⟨1⟩1 costs at most $|\alpha|$ by its eigenvalues and the pure-state distance bound. Control dephasing errors are as in P04.19 ⟨1⟩5.
>
> **⟨2⟩2.** A flag with intended probability $a>\gamma$ has actual probability $\tilde a\in[a-\gamma,a+\gamma]$ and conditional state distance at most $\gamma/\max(a,\tilde a)$.
>
> **Proof.** Read the flag by a two-outcome effect. If the two subnormalized successful states are $x,\tilde x$, the remaining flag block has trace norm difference at least $|a-\tilde a|$. Thus $\|x-\tilde x\|_1+|a-\tilde a|\le2\gamma$. Apply the triangle inequality after multiplying the difference of the normalized densities by the larger probability. The argument includes any reference.
>
> **⟨2⟩QED.** The summed precision and failure weights control both the observable prediction and the conditioned output. In particular a shrinking branch cannot be divided out at fixed additive precision.

**⟨1⟩6.** The balanced sign is sharp within the following restricted pulse class. Each pulse uses one coordinate program, angle of either sign, and the continued outcome of ⟨1⟩1. Along a successful branch allow only that sequence on the port and scalar phase corrections. Require the exact target sign up to a common success amplitude with $q/2$ positive and $q/2$ negative entries. For $m=qT$ pulses the maximum probability is $p(q,T)$.

**Proof.** Assume nonzero success and reduce each angle $\theta_j$ modulo $\pi$ into $(-\pi/2,\pi/2)$, absorbing common minus signs. A zero cosine would kill some coordinate since $q\ge2$.

> **⟨2⟩1.** Necessarily $\sum_j|\theta_j|\ge\pi q/2$.
>
> **Proof.** On each data coordinate the accumulated phase comes only from pulses with that label. Pair each target plus coordinate with a different minus coordinate. In each pair the difference of accumulated angles is $\pi$ modulo $2\pi$. Its absolute value is at least $\pi$. Sum the triangle inequalities for disjoint pairs.
>
> **⟨2⟩2.** The common success probability $p$ satisfies
> \[
> \log p=\frac{2(q-1)}q\sum_{j=1}^m\log\cos\theta_j
>       \le \frac{2m(q-1)}q\log\cos\frac{\pi q}{2m}.
> \]
>
> **Proof.** Average the log squared moduli over coordinates. Each cosine contributes to all but one coordinate. The function $\log\cos u$ is concave and decreasing for $0\le u<\pi/2$. Apply Jensen to $|\theta_j|$ and ⟨2⟩1.
>
> **⟨2⟩QED.** The right side at $m=qT$ is the logarithm in ⟨1⟩2, attained by its equal-angle construction. Since $-\log\cos u\ge u^2/2$ by integration of $\tan u\ge u$, the error of this pulse class at fixed even $q$ is bounded below by a positive constant times $1/m$ for large $m$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 construct the transfers, ⟨1⟩4–5 give the full instrument laws and precision budget, and ⟨1⟩6 proves the exact restricted optimum.

### Boundary and tests

- **Failure test.** A conversion using only the main outcome of the last pulse and ignoring earlier failures no longer has the displayed Kraus operator. Every discarded history must be counted as external failure.
- **Composition test.** A port-to-visible conversion followed by its outward conversion is identity on success with probability $p(q,T)^2$. Leaving the original port untouched has probability one. The extra cost is observable before conditioning.
- **Open.** These controls are supplied finite complex operations. No derivation of the coefficient field, analog precision or deterministic exact synthesis by unrestricted exchanges is implicit.
