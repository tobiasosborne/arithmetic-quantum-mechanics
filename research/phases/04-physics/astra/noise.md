# What is the optimal coherent loss under erasures and correlated displacement noise?

## P04.17 · Exact decoding performance for additive orbit codes · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, worst-reference performance and distance tradeoffs.

**Inputs.** (Code) The groups $H\le C\le X$, logical $K=C/H$, $d=|K|$, encoding $V$, displacement operators $W$, masks and counts of P04.16. (Noise) An arbitrary probability distribution $p$ on $M=X\times\widehat X$ acts after encoding by the random unitary channel $\sum_w p(w)W_w(\,\cdot\,)W_w^\dagger$. No independence among sites, shifts and phases is required. The decoder knows the law, not the sampled error. Known or flagged erasures will be a consequence. (Performance) Unrestricted trace-preserving recovery, $e$ and $F_*$ of P04.12.

**Output.** Put $N=C\times H^\perp$ and $S=H\times C^\perp$. A syndrome is a coset $s$ in $M/N$. Fix a representative $w_s$ and push $p$ onto pairs $(s,\lambda)$ where $\lambda\in N/S$ is the class of $w-w_s$ in additive label notation. Then
\[
  1-e=F_*^2=p_*=\sum_s \max_\lambda p(s,\lambda).
\]
Exact recovery of *every* channel with Kraus operators in the span of a chosen displacement set holds by a common decoder exactly if no two chosen elements of the same syndrome have distinct logical classes. This tests all pair products, including coherent sums. For erasure of a known mask $A$,
\[
 1-e_A=F_{*,A}^2=\ell_A^{-1}
   =\exp[-I_\Omega(R:A)],\qquad (1-e_A)(1-e_{A^c})=d^{-2}.
\]
For an input-independent random erasure with observed mask average $1/\ell_A$ over that distribution for $1-e$ and $F_*^2$.

Let $d_Z$ be the smallest support of a character in $H^\perp\setminus C^\perp$ and $d_X$ the smallest support in $C\setminus H$. For $d>1$ the first distinguishing support of *some* two basis alternatives is $d_Z$ and the first uncorrectable erasure has size $D=\min(d_X,d_Z)$. All unknown errors of at most $t$ sites, in the linear span of such errors, are simultaneously correctable exactly when $2t<D$. For equal site cardinality $q>1$ one has
\[
 d_X+d_Z\le n+2-\log_q d .
\]
In particular full-order hiding forces a one-site logical shift. The heterogeneous form is proved below.

**Arrows and laws.** Consecutive independent displacement channels compose by convolution, and their adjoints move observables by inverse displacements. The error of the optimum changes by at most $\epsilon$ under a perturbation of reference trace distance $\epsilon$ on the encoded noise channel. Repaired steps add at most their errors. Discard without repair uses the union rule. Implementation of a global optimum may require global syndrome measurement and classical computation.

**Depends.** Local proofs P04.16 [⟨1⟩1 and 4–6](additive-code.md#proof) at `da6cf05`, P04.12 [⟨1⟩1–2 and 4–7](recovery.md#proof) at `de35bd0`. Shift and phase labels are an abelian group only after ignoring their scalar in products. The scalar is retained in the pair-product argument.

### Proof

**⟨1⟩1.** Error images in different syndromes occupy orthogonal subspaces. In a syndrome, removing its representative leaves precisely the indicated logical unitary up to a scalar.

**Proof.** Write $P=VV^\dagger$. By P04.16 ⟨1⟩4,5 the label of $W_w^\dagger W_{w'}$ is $w'-w$ times a unit scalar at the operator level. Its compression by $P$ is zero outside $N$. Inside $N$ the physical unitary preserves the code and acts logically as the indicated shift and phase. The kernel of these logical labels is $S$. The scalar is harmless for a channel and is part of $c_{w,w'}P$ for exact correction. Each syndrome subspace is the range of $W_{w_s}V$. The statements are independent of representative by changing logical origin within the syndrome.

**⟨1⟩2.** Exact correction of the whole error span is equivalent to the claimed pair condition.

**Proof.** If the condition holds, in each occupied syndrome measure its subspace, undo $W_{w_s}$, decode by $V^\dagger$ on the code and undo its unique logical label. Extend outside these orthogonal subspaces by any trace-preserving replacement. Each Kraus combination within a given syndrome then acts as a scalar on the logical system in every branch, so the trace-preserving sum returns the identity. Equivalently, bilinearity in the pair products of ⟨1⟩1 gives the full scalar equations $P E^\dagger F P=c_{E,F}P$. If two labels conflict in a syndrome, their product compresses to a nonscalar logical displacement, since the nonidentity logical matrices are orthogonal to the identity by P04.16 ⟨1⟩5 / ⟨2⟩2. The equal mixture of the two unitaries violates P04.12 ⟨1⟩1–2,7 and cannot be corrected.

**⟨1⟩3.** A maximum-probability logical correction in each syndrome attains $1-e\ge p_*$ and $F_*^2\ge p_*$.

**Proof.** Use the procedure from ⟨1⟩2, choosing a maximizing logical label for each syndrome. The residual channel is a mixture of logical displacements including identity with weight $p_*$. On any reference input the other branches contribute at most $1-p_*$ to trace distance. The squared fidelity with a pure reference input is the overlap probability, at least $p_*$.

**⟨1⟩4.** No channel can improve either performance bound.

**Proof.** Test the normalized maximally entangled vector $\Phi$ between a logical input and its reference. In each syndrome identify its image isometrically with $K$'s Hilbert space via $W_{w_s}V$.

> **⟨2⟩1.** The weighted joint state in that syndrome is bounded above as an operator by $\max_\lambda p(s,\lambda)$ times identity on the image times reference.
>
> **Proof.** The vectors obtained by applying distinct logical displacements to one half of $\Phi$ are orthonormal. Their inner products are normalized traces of logical displacement products, zero for different labels by P04.16 ⟨1⟩5 / ⟨2⟩2. The state is diagonal in this orthonormal list with the stated weights.
>
> **⟨2⟩2.** The maximum overlap contribution of the syndrome after an arbitrary decoder is at most that same maximum weight.
>
> **Proof.** Restrict the decoder to the syndrome isometry to obtain a channel $T_s$ on the logical matrix space. Complete positivity preserves the operator bound in ⟨2⟩1. Its identity term has overlap $\langle\Phi|(T_s(1)\otimes1)|\Phi\rangle=\operatorname{Tr}(T_s(1))/d=1$.
>
> **⟨2⟩QED.** The syndrome mixture has no off-block entries. Sum the bounds over $s$. This single input bounds the squared worst-case fidelity by $p_*$. The test effect $|\Phi\rangle\langle\Phi|$ gives trace distance at least $1-p_*$ by P04.12 ⟨1⟩4 / ⟨2⟩2.

**⟨1⟩5.** The formula for erasure and observed random masks holds.

**Proof.** Averaging all characters supported on $A$ kills each matrix entry whose two $A$ labels differ by character orthogonality. Averaging the shifts then replaces the $A$ factor by maximally mixed, independent of the survivor state. This is equivalent to erasure because one can append or discard that fixed factor. For the uniform distribution on supported displacement labels each occupied syndrome is uniform on a coset of the supported normalizer $N\cap M_A$, where $M_A=X_A\times\widehat X_A$. Its image in $N/S$ has order $\ell_A$ by P04.16 ⟨1⟩5. Thus the largest conditional logical probability is exactly $1/\ell_A$. Use ⟨1⟩3–4 and the entropy and balance identities in P04.16 ⟨1⟩5–6. With a classical mask flag the conditional decoders attain the average identity weight. The same maximally entangled input bounds every flag's contribution from above by the same reasoning, so both averages are exact.

**⟨1⟩6.** The distance claims hold, including for errors coherent across different locations.

**Proof.** A mask distinguishes some basis pair exactly when $a_A>1$ by P04.16 ⟨1⟩3. Its phase image is nontrivial precisely then by that proof's ⟨1⟩5 / ⟨2⟩1. Likewise $b_A>1$ means there is a nontrivial supported shift. These give $d_Z,d_X,D$ by ⟨1⟩5. Local displacements span every local matrix algebra. Products of two errors on at most $t$ sites each have support at most $2t$, so the pair criterion holds for $2t<D$. If $2t\ge D$, split a minimum logical displacement over two disjoint supports of size at most $t$. Taking the adjoint of the first factor and the second as errors gives a pair with nonscalar compressed product, forbidden by ⟨1⟩2.

**⟨1⟩7.** For disjoint masks $A,B$ with $a_A=1$ and $b_B=1$, one has $d\le |X_{(A\cup B)^c}|$.

**Proof.** Since $\pi_A C=\pi_A H$, subtract a suitable $H$ element from each representative to make its $A$ component zero. If two resulting representatives agree off $A\cup B$, their difference lies in $C_B=H_B$, so they represent the same logical class. This proves injectivity on the remaining coordinates. If $d>1$ it rules out covering the sites by disjoint masks of sizes below $d_Z,d_X$. Choose disjoint masks of sizes $d_Z-1,d_X-1$, possible since otherwise smaller ones could cover. At equal dimension $q$ take logarithms of the resulting bound. For $d_Z=n$ this gives $d_X<2$ and hence $d_X=1$.

**⟨1⟩8.** The noise laws and perturbation budget hold.

**Proof.** Composition multiplies displacements up to phases as in P04.16 ⟨1⟩5 / ⟨2⟩2. Conjugation of a density removes the phases, so summing independent probabilities gives convolution. Adjoint conjugation reverses the unitary. By P04.12 ⟨1⟩4 / ⟨2⟩2 and ⟨1⟩7 every fixed decoder changes its reference error by at most the channel perturbation. Apply both directions and minimize. The repaired and unrepaired composition laws are P04.12 ⟨1⟩7.

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish optimal recovery and all error products, ⟨1⟩5 evaluates arbitrary erasures and flags, and ⟨1⟩6–8 give distance, size and composition laws.

### Boundary and tests

- **Failure test.** On the two-label parity orbit any nonempty proper erasure has $\ell_A=2$, giving $e_A=1/2$. Perfect hiding of basis alternatives is compatible with this fixed loss.
- **Composition test.** Erasure of all sites has $\ell_A=d^2$ and a maximally mixed decoder is optimal. Separately correctable erased masks may have union of order $\ell>1$. Correcting before the second loss permits identity, when the first recovery and re-encoding are available.
- **Open.** The maximum-probability rule is an optimality statement, not an efficiency assertion. Unknown correlations, fault-prone syndrome extraction and non-displacement noise beyond the stated continuity budget require further input.
