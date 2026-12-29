# Can calibrated classical names be written coherently onto anonymous ports?

## P04.19 · Deterministic writing with a recorded phase · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, a local exchange implementation for the common record register.

**Inputs.** (Anchor) A $q$-dimensional complex port with an anonymous coordinate basis $P$ and a second basis $F$ unbiased to it. Coordinate kets are defined in the convention that a chosen $F_*$ is a positive constant vector. Name a local coordinate token $0$ and choose all $F_y$ ket phases positive there. Write $h_y(x)=\sqrt q\langle x|F_y\rangle$, obtainable by the four-cycle formula in P04.5. No group law of the port is assumed. (Control) Reusable coordinate rays, destructive $F$ readout, controlled permutations of like copies, and finite calibrated visible controls with known preparations, unitaries, measurements, classical records and feed-forward. No coherent coordinate gate on the physical port is supplied. Relative control phases are charged. Preparations of the same requested ray can have unrelated global ket phases.

**Output.** Using $q+1$ coordinate preparations, a multiplexed family of $q$ swaps and $q$ destructive readouts, one can implement the isometry
\[
 |x\rangle_{\rm vis}\longmapsto |x\rangle_{\rm vis}|x\rangle_{\rm port}
\]
exactly, deterministically and with arbitrary spectators. This copies a basis index coherently and does not clone an unknown vector. Let $r=\lceil\log_2 q\rceil$ and fix any binary naming $b(x)$ of length $r$. A final measurement of the visible register in a Hadamard basis implements the transfer to the port with a uniform known outcome $m$ and phase
$Z_m|x\rangle=(-1)^{m\cdot b(x)}|x\rangle$.
Branch probability is $2^{-r}$, including the identity-phase branch $m=0$. All outcomes can be used if operations and decoder are transported along the reported phase. Forgetting the record dephases the output. A common phase of the entire transfer has no meaning unless a bypass is also supplied.

**Application.** For the blocks of P04.18, bounded incidence and ideal comparison resources, this implements the coherent isometry of every record block in parallel on a graph of bounded degree with constant depth, constant local workspace and known local phase frames. The whole code has exactly the same erasure performance conditional on the records. The visible input code state must still be prepared. Its coefficients are not inferred from a classical selector.

**Arrows and laws.** Frames multiply on one coordinate register by addition of $m$ modulo two. For a known frame $Z$ at an interface, replace each following operation by its transported version, or physically correct $Z$ before a fixed operation. An unadjusted downstream test of a coherent state can change. Independent preparations compose by product of the recorded outcomes. Calibration errors and physical gate errors add in the reference norm as specified below.

**Depends.** Local proofs P04.5 [⟨1⟩2 / ⟨2⟩1](local.md#proof) at `e70f9ff` for the anchor convention alone, P04.12 [⟨1⟩4,7](recovery.md#proof) at `de35bd0` for channel error composition and P04.18 [⟨1⟩1,3,5](css.md#proof) at `f33f540` for the application. Comparison only with the coordinate bank of [P02.8](../../02-rings/astra/05-process.md#p028--a-universal-heralded-compiler-with-no-calibrated-register-gates), GPT-6.3 Astra at `f10cf81`, ⟨1⟩2–3. The selected-output bank there uses a different final measurement. This construction keeps *every* bank reading and corrects on the visible register.

### Proof

**⟨1⟩1.** Prepare one output slot in coordinate ray $0$ and a bank of $q$ copies with one token for each coordinate ray. Controlled by the visible label $x$, swap the output with bank position $x$. Measure each bank slot in $F$, obtaining $y=(y_j)_j$. The resulting amplitude on the branch labelled $x$ is
\[
 B(y) h_{y_x}(x)\,|x\rangle_{\rm vis}|x\rangle_{\rm port},
 \qquad B(y)=\prod_j\langle F_{y_j}|j\rangle,
 \qquad |B(y)|=q^{-q/2},
\]
up to a common unobserved scalar phase.

**Proof.** Only position $x$ has changed in the bank. Relative to the product $B(y)$ its overlap changes by $\langle F_{y_x}|0\rangle/\langle F_{y_x}|x\rangle=1/\overline{h_{y_x}(x)}=h_{y_x}(x)$ by unbiasedness. The preparation phases of the $q+1$ input vectors occur once each in every branch, as do the readout phases of the specified outcomes. The ratio thus uses only the dephasing obtained from P04.5 ⟨1⟩2 / ⟨2⟩1.

**⟨1⟩2.** Multiplication on the visible register by $\overline{h_{y_x}(x)}$ gives the deterministic isometry.

**Proof.** The factor is a known unit scalar for each controlled label. After correction the Kraus operator for $y$ is the displayed isometry times $B(y)$ up to a common phase. All $q^q$ outcomes have probability $q^{-q}$ independently of the visible input, including a reference. Summing the branch maps therefore leaves the isometry exactly.

**⟨1⟩3.** A visible Hadamard measurement transfers the state to the port with known sign frame, and the frame record is operationally necessary for this implementation.

**Proof.** Embed the visible labels as $|b(x)\rangle$ in $r$ bits. The Hadamard amplitude to $m$ is $2^{-r/2}(-1)^{m\cdot b(x)}$. Acting on the correlated isometry of ⟨1⟩2, the output operator is $2^{-r/2}Z_m$ under the port identification. Independence from any spectator follows by linearity and $Z_m^\dagger Z_m=1$. Summing over $m$ without flags kills off-diagonal entries by binary character orthogonality. When $q=1$ the convention is one empty outcome.

**⟨1⟩4.** A bounded block of the arithmetic CSS realization is preparable up to the recorded local phase with the stated resources.

**Proof.** The visible controls can isometrically send $|s\rangle$ to the positive uniform superposition on the two explicit coordinate supports in P04.18 ⟨1⟩1, by completing two orthonormal columns to a unitary. They depend on the calibrated local token orders, not on the unknown logical amplitudes. Apply ⟨1⟩2–3 to every port copy. Each recorded phase is a unitary on a single copy, so their product is local within each record. For any erasure of whole blocks the surviving state differs by the reported product on just the surviving blocks, since traced-out conjugations cancel. An unrestricted decoder may compose with its inverse; conversely a decoder on the new state gives one on the old by composition with the product. Thus the optima coincide. Within bounded degree and block size, the required controlled operations use only bounded registers and can be scheduled in finitely many colours of disjoint neighbourhoods. Their strength is bounded by the Hermitian logarithm on each fixed-size gate. No resource for preparing an arbitrary visible-code input is inferred.

**⟨1⟩5.** The frame and error laws are independent of calibration choices.

**Proof.** In the same naming $Z_{m'}Z_m=Z_{m'+m}$. With any composable intended operators $A,B$ and actual coordinate frames $Z_0,Z_1,Z_2$, the adjusted product $(Z_2BZ_1^\dagger)(Z_1AZ_0^\dagger)$ equals $Z_2 BA Z_0^\dagger$. The identity and tensor laws follow by cancellation. If the estimated correction phases deviate by at most $\alpha$ in complex modulus, the visible diagonal unitary on each branch differs by operator norm at most $\alpha$. On a unit vector with any reference the vector displacement is bounded by that norm, and trace distance of pure states is bounded by vector displacement. By convexity and the identical outcome probabilities in ⟨1⟩2 the reference trace error is at most $\alpha$. Sum additional gate errors by P04.12 ⟨1⟩4,7. In P04.18 the ideal phases form a finite alphabet and the rounding promise there can make this calibration error zero conditional on the correct table.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the exact visible-to-port interface, ⟨1⟩4 realizes the arithmetic encoding up to flags, and ⟨1⟩5 proves the composition and precision budget.

### Boundary and tests

- **Failure test.** Using identical destructive readout bases for the bank and the coordinate inputs instead of unbiased ones can reveal $x$ and remove the coherence in ⟨1⟩1. Dropping the phase flags destroys coherence already at $q=2$ for the equal superposition.
- **Composition test.** A subsequent recorded equal sign on the same logical interface cancels the first sign. Passing it through an unadjusted Hadamard instead exchanges a phase error for a bit error. A physical implementation of the adjusted arithmetic gate still has to be provided.
- **Open.** Fixed-frame delivery and transfer of an unknown port state back into visible memory require an additional step. The present writer is exact conditional on retaining or interpreting its classical flags.
