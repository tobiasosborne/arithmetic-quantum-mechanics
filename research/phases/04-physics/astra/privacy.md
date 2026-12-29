# Can equality on every proper physical region protect a quantum alternative?

## P04.13 · Simultaneous pure-state decomposition and exact recovery loss · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, sharp separation of maximal classical hiding from coherent correction.

**Inputs.** (Common states) $n\ge3$ finite sites with Hilbert spaces $H_i$ and an isometry $V:\mathbb C^d\to\bigotimes_i H_i$. Its orthonormal columns $|\psi_a\rangle$ are the pure alternatives. (Privacy) Tracing out any single site gives exactly the same density for every $a$. This is equality on the fixed physical algebra, with no relabelling or auxiliary environment. By further traces it covers every proper marginal.

**Output.** Privacy holds exactly when, after ignoring unused local subspaces, there are orthogonal local blocks $H_i=\bigoplus_\lambda H_{i,\lambda}$, unit vectors $\phi_\lambda\in\bigotimes_i H_{i,\lambda}$, positive weights $\sum_\lambda p_\lambda=1$ and phases $z_{\lambda a}$ such that
\[
  \psi_a=\sum_\lambda\sqrt{p_\lambda} z_{\lambda a}\phi_\lambda,\qquad
  \sum_\lambda p_\lambda\overline{z_{\lambda a}}z_{\lambda b}=\delta_{ab}.
\]
Take $z_{\lambda1}=1$ and merge blocks of the same phase profile. Then the occupied subspaces and phase profiles are intrinsic to the chosen kets up to permutation. In particular $d\le\min_i\dim H_i$. If every site has dimension $d$, each block is a line, $p_\lambda=1/d$, and the phase matrix divided by $\sqrt d$ is unitary.

For **every** nonempty proper erasure, the channel to the remaining sites is measure-and-prepare. For the coherent code spanned by the alternatives, the optimum reference trace error is exactly $e=1-1/d$ and optimum worst-case root fidelity is $F_*=1/\sqrt d$ in P04.12. For every $a\ne b$ the cross marginal on the erased sites has trace norm one. A single surviving site already allows an optimal recovery. This obstruction therefore holds even with unconstrained recovery resources.

**Robust part.** On any bipartition with survivors $B$, including $n=2$, if the surviving densities for basis alternatives have pairwise trace distance at most $\epsilon$, then
\[
 e\ge(1-1/d)(1-\epsilon),\qquad
 F_*^2\le 1/d+(1-1/d)\epsilon,\qquad
 \|\operatorname{Tr}_B|\psi_a\rangle\langle\psi_b|\|_1\ge1-\epsilon
 \quad(a\ne b).
\]

**Arrows and laws.** A common tensor product unitary carries the blocks and the optimal instrument along. Independent changes for each alternative are not such a map. Discarding more sites leaves the same measure-and-prepare probabilities while a nonempty proper set survives. Phase multiplication on a block composes by multiplication. Recovery errors after re-encoding obey P04.12.

**Depends.** Local proof P04.12 [⟨1⟩4,6–7](recovery.md#proof) at `de35bd0` for reference distances, purification overlaps and composition. [FDY](sources.md#fdy) is a comparison on phase decompositions, not an imported proof.

### Proof

**⟨1⟩1.** On each one-site support there is a unique unitary $U_{ia}$ with $U_{ia}\psi_1=\psi_a$, writing identities on the other sites implicitly.

**Proof.** Diagonalize the common marginal on all sites other than $i$. In each purification its matrix coefficients on positive-eigenvalue basis vectors, divided by the square roots of the eigenvalues, are an orthonormal basis of the site support. This follows by computing the marginal entries. The unitary mapping the first such basis to the second gives the desired relation. The supports at $i$ coincide by (Privacy) on that single site. Uniqueness follows because an operator at $i$ killing $\psi_1$ kills each of the spanning coefficient vectors. Ignore the common kernel at every site.

**⟨1⟩2.** At every site these unitaries commute on its support.

**Proof.** Choose $j,k$ different from each other and from $i$. On $\psi=\psi_1$ one has
\[
 U_{ia}U_{ib}\psi
 =U_{ia}U_{jb}\psi
 =U_{jb}U_{ka}\psi
 =U_{ka}U_{ib}\psi
 =U_{ib}U_{ia}\psi .
\]
Each replacement on the rightmost vector uses ⟨1⟩1 and each interchange uses different sites. Apply the spanning property of ⟨1⟩1 to the commutator.

**⟨1⟩3.** Simultaneous local eigenspaces give exactly the claimed form and dimension bounds.

**Proof.** Diagonalize the commuting normal matrices at each site by restricting successively to common eigenspaces. Use the tuple of eigenvalues indexed by $a$ as profile $\lambda$, with first coordinate one.

> **⟨2⟩1.** Only tensor blocks with the same profile at all sites have a nonzero component of $\psi$.
>
> **Proof.** In any product block the difference $U_{ia}-U_{ja}$ acts by the difference of the corresponding eigenvalues. It kills $\psi$ for every $i,j,a$ by ⟨1⟩1. A nonzero component therefore forces equality of every coordinate. Each occupied local block occurs, since we already restricted to the one-site support.
>
> **⟨2⟩2.** Normalize those components to $\phi_\lambda$ and take $p_\lambda$ equal to their squared norms. The formula for $\psi_a$ and the orthogonality identity follow.
>
> **Proof.** Apply $U_{ia}$ to $\psi$ and pair the results in mutually orthogonal blocks. The occupied profiles are unique by ⟨1⟩1 and their joint spectral projectors. For any proposed decomposition with merged distinct profiles, the scalar actions on its blocks give precisely those same $U_{ia}$ on the occupied supports.
>
> **⟨2⟩3.** There are at least $d$ blocks and at most $\min_i\dim H_i$. In the saturated equal-dimensional case the weights are $1/d$.
>
> **Proof.** The weighted phase matrix $(\sqrt{p_\lambda} z_{\lambda a})$ has $d$ orthonormal columns. Every profile uses a nonzero subspace at every site. In the square case its rows also have norm one.
>
> **⟨2⟩QED.** Conversely tracing out any one site removes every cross-block term by local orthogonality. The surviving diagonal sum is independent of $a$. This proves both directions.

**⟨1⟩4.** For any nonempty proper surviving region $B$, the channel is
\[
 N_B(X)=\sum_\lambda d p_\lambda\operatorname{Tr}(P_\lambda X)\,\rho_{\lambda,B},
 \qquad
 P_\lambda=|u_\lambda\rangle\langle u_\lambda|,
 \quad (u_\lambda)_a=\overline{z_{\lambda a}}/\sqrt d,
\]
where $\rho_{\lambda,B}$ is the marginal of $\phi_\lambda$. The output states have mutually orthogonal one-site supports on every site of $B$.

**Proof.** Expand $V X V^\dagger$ in ⟨1⟩3. The trace over at least one lost site removes cross-block terms, yielding the displayed formula. The weighted phase identity is $\sum_\lambda d p_\lambda P_\lambda=1$. The support statement follows from $\phi_\lambda\in\bigotimes_i H_{i,\lambda}$. Further proper restrictions just trace the $\rho_{\lambda,B}$. Interchanging survivors and lost sites gives cross marginals $\sum_\lambda p_\lambda z_{\lambda a}\overline{z_{\lambda b}}\rho_{\lambda,A}$. Their trace norms are the sum of the block norms, namely one.

**⟨1⟩5.** The optimal recovery errors and fidelities are as stated.

**Proof.** Read the block on one surviving site and prepare $P_\lambda$ as a logical state, extending the measurement arbitrarily outside the support.

> **⟨2⟩1.** The recovered channel is a convex mixture with weight $1/d$ on the identity.
>
> **Proof.** The channel is $\Phi(X)=d\sum_\lambda p_\lambda P_\lambda X P_\lambda$ since each $P_\lambda$ has rank one. Using the resolution in ⟨1⟩4, expand
> \[
> \Phi(X)-X/d
>   = d\sum_\lambda p_\lambda (P_\lambda-1/d) X (P_\lambda-1/d).
> \]
> The right side is completely positive, with trace $(1-1/d)\operatorname{Tr}X$. Divide by that factor when $d>1$. For $d=1$ the result is the identity.
>
> **⟨2⟩2.** The decoder has $e\le1-1/d$ and $F_*^2\ge1/d$.
>
> **Proof.** On any state with a reference, the identity component is unchanged. The remaining component can contribute at most its weight to trace distance. For a pure reference input the overlap probability with the original vector is at least the identity weight.
>
> **⟨2⟩3.** No decoder can improve either bound.
>
> **Proof.** All input basis vectors have the very same surviving density. Measuring any decoded version in the logical basis therefore gives at least one true input probability at most $1/d$. Its error in trace distance is at least $1-1/d$ by the corresponding effect, and its fidelity squared at most $1/d$.
>
> **⟨2⟩QED.** The single-site decoder attains both bounds.

**⟨1⟩6.** The robust bounds hold without using the exact decomposition.

**Proof.** Let $\rho_a$ denote the surviving density and $\bar\rho$ their uniform average. Convexity gives $D(\rho_a,\bar\rho)\le(1-1/d)\epsilon$. The probability of correct basis readout after any decoder averaged over a uniform input is at most $1/d+(1-1/d)\epsilon$, by replacing each $\rho_a$ by $\bar\rho$ in that event and using the effect bound in P04.12 ⟨1⟩4 / ⟨2⟩2. Use the worst basis input as in ⟨1⟩5 / ⟨2⟩3. The trace norm of the cross marginal on the lost sites equals $F(\rho_a,\rho_b)$ by the overlap maximization in P04.12 ⟨1⟩4 / ⟨2⟩1 with the lost sites purifying the survivors. Indeed the contraction pairing is the trace dual pairing with that cross marginal. P04.12 ⟨1⟩4 / ⟨2⟩3 gives the lower bound.

**⟨1⟩7.** The decomposition and loss statements respect the declared maps.

**Proof.** Conjugating every $U_{ia}$ by the same local unitary at $i$ carries their joint spectral projectors to the new ones. The decoder conjugates by the inverse on its measured site. Products of block scalars compose by multiplication. The restriction law follows from ⟨1⟩4 and the repaired channel composition from P04.12 ⟨1⟩7.

**⟨1⟩QED.** Steps ⟨1⟩1–3 classify simultaneous hiding, ⟨1⟩4–5 establish the exact optimal coherent loss, and ⟨1⟩6–7 cover perturbations of the privacy hypothesis and composition.

### Boundary and tests

- **Failure test.** At two sites four orthogonal Bell vectors have identical single-site marginals in dimension two. The two distinct auxiliary sites needed in ⟨1⟩2 are absent, so the structural dimension bound would be false there.
- **Composition test.** On a length-$n$ repetition basis in the Fourier logical coordinates, erasing several sites with at least one survivor keeps the same measurable phase-block label. Tracing every site removes even that label. Inserting a repair changes the channel to the decoder's output before the next injection.
- **Open.** The quantitative no-go survives small marginal errors, but no dimension-free perturbative reconstruction of the entire block decomposition has been assumed.
