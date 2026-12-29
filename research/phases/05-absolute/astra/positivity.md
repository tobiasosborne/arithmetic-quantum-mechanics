# How large an ancilla can test an anonymous process?

P05.absolute@1 · P05.5 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.5 · Complete positivity, dilation and a sharp finite test

**Inputs.** All assumptions and indices of [P05.4 v1](processes.md),
3199bfc. Write $T$ in (N), with control spaces $A_m,B_n$, loss $r$,
coefficient matrix $C_r$ and extraction rank $M$. Let $k\ge1$ be an
integer. Require ordinary positivity of $T_H\otimes\mathrm{id}_{M_k}$ on
all finite sizes for the $k$-positive condition. CP requires every $k$.

For $u\in\mathbb C^{I_r}$ reshape just its $n=0$ part as a matrix
$U_0(u)$ with rows $b\in B_0$ in the chosen basis and columns $(a,\sigma)$
at $m=r$. An absent block has rank zero. Define
$q_r(u)=\sum_{ij}c^r_{ij}u_i\bar u_j$, the usual quadratic form on
$\bar u$. Write $b_0=\dim B_0$.

**Output.** The following conditions are equivalent.

1. The family is CP.
2. The single process matrix $J$ at size $M$ in P05.4 ⟨1⟩6 is positive
   semidefinite.
3. Every $C_r$ is positive semidefinite.
4. There exists an amplitude $V:A\to B\otimes E$ in (A) with finite
   graded $E$ and $T_H(Z)=\operatorname{Tr}_{E(H)}(V_H ZV_H^\dagger)$
   for every $H$. One can take $\dim E_r=\operatorname{rank} C_r$.

More precisely, $k$-positivity is equivalent to
\[
 q_r(u)\ \text{real and nonnegative for every }r,u
     \text{ with }\operatorname{rank}U_0(u)\le k.                      \tag{P}
\]
Thus $k=\max(1,b_0)$ suffices uniformly and is sharp across inputs.
In particular positivity alone implies CP when the output retains an
anonymous wire in every degree, or has only a scalar vacuum in addition.
Without that hypothesis positivity and complete positivity can differ.

**Laws.** (P) is basis independent. CP is preserved under composition,
tensor, nonnegative linear combination and direct-sum flags. A process
with an environment uses coherent amplitudes before discard. No
normalization is inferred from positivity.

**Depends.** Local proofs P05.4 v1, 3199bfc, ⟨1⟩1–7 for the exact orbit
formula and principal block, P05.3 v1, [amplitudes](amplitudes.md),
fa9e531, ⟨1⟩2–3 for permutation amplitudes. Both apply to this very
family and the same lifted controls. No external dilation or commutant
theorem is needed.

**⟨1⟩1.** CP implies condition 2, which implies condition 3.

**Proof.** Take the ancilla to be a copy of the input at size $M$.
Apply the amplified map to the projector without normalization on
$\sum_x |x\rangle\otimes|x\rangle$ where $x$ ranges over the full input
basis including the controls. The resulting entries are exactly those
of $J$. Its principal submatrices in P05.4 ⟨1⟩6 are the $C_r$.

**⟨1⟩2.** Condition 3 implies condition 4, and 4 implies CP.

**Proof.** Diagonalize each positive matrix to write
$c^r_{ij}/r!=\sum_{\ell=1}^{\operatorname{rank} C_r}
v^r_{\ell i}\overline{v^r_{\ell j}}$. In the $\ell$th environment
control of degree $r$ use the amplitude $\sum_i v^r_{\ell i}K_i$.
It has degree $m=n+r$ on each term, so it belongs to (A). Summing over
the environment basis in the partial trace gives (N). On amplification
each term of that partial trace is conjugation by a rectangular matrix
tensored with the identity, which preserves positivity. Empty factors
give the zero process.

**⟨1⟩3.** Condition (P) implies $k$-positivity.

**Proof.** On an input vector $\xi$ and output test vector $\eta$, both
with ancilla $\mathbb C^k$, set
$u_i(t)=\langle\eta,(K_{i,t}\otimes1)\xi\rangle$. Expansion of (N)
gives the real test sought as
\[
 \langle\eta,(T_H\otimes\mathrm{id})(|\xi\rangle\langle\xi|)\eta\rangle
             =\sum_r\frac1{r!}\sum_t q_r(u(t)).                       \tag{1}
\]
For $n=0$ its entries are
$\sum_{\ell=1}^k\bar\eta_{0,b,\ell}\xi_{r,a,\sigma^{-1}t,\ell}$,
hence the matrix factors through $k$ columns. Every summand is nonnegative
by (P). Spectral decomposition of an arbitrary positive input and
polarization on outputs give positivity.

**⟨1⟩4.** For fixed $r$ every test in (P) is the limit of tests (1)
with no unwanted nonvanishing term.

**Proof.** Fix $u$ with the rank bound. Use an arbitrary finite carrier
large enough for the following disjoint lists of basis letters. Vectors
in positivity tests need not be normalized.

> **⟨2⟩1.** Choose a word $t_0$ of $r$ distinct letters. For every
> positive retained degree $n$ represented in $I_r$ and every basis
> index $b$ of $B_n$, choose a disjoint list $z_{nb}$ of $n$ distinct
> fresh letters. All lists are pairwise disjoint.
>
> **Proof.** A size of at least
> $\max(1,r+\sum_{n>0:\,A_{n+r}\ne0} n\dim B_n)$ suffices.
>
> **⟨2⟩2.** On degree $m=r$ of the input and the vacuum output choose
> entries so that $u_i(t_0)=u_i$ for all $n=0$ rows.
>
> **Proof.** Factor $U_0(u)_{b,(a,\sigma)}=
> \sum_{\ell=1}^k \bar y_{b\ell} x_{a\sigma\ell}$ by a rank factorization,
> padding by zero columns. Put $\eta_{0,b,\ell}=y_{b\ell}$ and
> $\xi_{r,a,\sigma^{-1}t_0,\ell}=x_{a\sigma\ell}$. These input words
> are distinct for distinct $\sigma$, including the empty-word case.
>
> **⟨2⟩3.** For each remaining $i\in I_r$, take
> $\xi_{m,a,\sigma^{-1}(z_{nb},t_0),1}=\epsilon u_i$ and put
> $\eta_{n,b,z_{nb},1}=\epsilon^{-1}$ for every such $n,b$, with
> $\epsilon>0$. Set unspecified entries to zero.
>
> **Proof.** The disjoint lists and distinct letters make input
> assignments unambiguous. The only possible retained nonempty test
> word from such an input is its own $z_{nb}$ in the specified order.
> No such word can come from the input of ⟨2⟩2. The required suffix
> must then be a permutation of $t_0$, and the loss must be $r$.
>
> **⟨2⟩4.** At loss $r$, the sum of (1) is exactly $q_r(u)$.
>
> **Proof.** At $t_0$ the two factors $\epsilon,\epsilon^{-1}$ cancel
> and ⟨2⟩2–3 realize $u$. At $h t_0$, the row vector is permuted by
> $i\mapsto h^{-1}i$, including the vacuum rows. The simultaneous
> $S_r$ invariance of $C_r$ makes all $r!$ quadratic values equal.
> Other words give zero.
>
> **⟨2⟩5.** Other losses contribute a quantity tending to zero.
>
> **Proof.** By ⟨2⟩3 only a vacuum output can contribute at other losses.
> It uses a positive-retained-degree input of ⟨2⟩3 with amplitude scaled
> by $\epsilon$, paired with a vacuum test independent of $\epsilon$.
> Both entries of the quadratic expression acquire that factor.
> The finite remainder is exactly $\epsilon^2$ times a fixed number.
>
> **⟨2⟩QED.** Let $\epsilon$ decrease to zero after fixing the finite
> size, arrays and factorization. The real nonnegative cone is closed.
> Thus $k$-positivity implies (P).

**⟨1⟩5.** The threshold is sharp across the stated class.

**Proof.** If $k\ge b_0$, (P) tests all vectors, hence implies condition 3.
For $1\le k<b_0$ use only vacuum input and output controls of the same
size $b_0$, and put $R_k(Z)=k\operatorname{Tr}(Z)I-Z$.

> **⟨2⟩1.** $R_k$ is $k$-positive.
>
> **Proof.** For a vector $\xi\in\mathbb C^{b_0}\otimes\mathbb C^k$
> diagonalize its reduced ancilla matrix $\rho$. Write
> $\xi=\sum_{s=1}^l\sqrt{\lambda_s}v_s\otimes e_s$ in that basis,
> where the nonzero columns divided by their lengths are orthonormal,
> $\lambda_s>0$ and $l\le k$. Cauchy–Schwarz bounds the square of its
> inner product with any $\eta$ by
> $l\sum_s\lambda_s|\langle v_s\otimes e_s,\eta\rangle|^2
> \le k\langle\eta,(I\otimes\rho)\eta\rangle$.
> This gives positivity on pure inputs, hence on their positive sums.
>
> **⟨2⟩2.** $R_k$ fails $(k+1)$-positivity.
>
> **Proof.** Use the normalized vector with $k+1$ equal diagonal
> components on matching basis pairs. Its reduced ancilla matrix is
> $I/(k+1)$. The amplified output has expectation $k/(k+1)-1<0$
> on the same vector.
>
> **⟨2⟩QED.** These vacuum maps are automatically natural. Scaling by
> $1/(k b_0-1)$ even makes the trace rule exact. Additional zero output
> blocks leave the witness unchanged.

**⟨1⟩QED.** Steps ⟨1⟩1–2 establish the CP equivalences. Steps ⟨1⟩3–5
give the sharp ancilla test. Basis independence follows from equivalence
to positivity on all vectors. Composing and tensoring dilations concatenates
their environments. Orthogonal flags and square roots of nonnegative
weights implement sums. This gives the closure laws.

## Boundary and use

**Adapter.** P04 can test complete positivity by a finite block criterion
provided the naturality promise holds. The ancillary space for ⟨1⟩1 can
be much larger than $b_0$. Step ⟨1⟩4 trades ancilla size for retained
letters and a limiting argument, with no uniform noisy-tomography guarantee.
Discarding two wires in either order gives CP maps by step ⟨1⟩2 and
the composite suffix rule of P05.4. The scaled $R_1$ on two vacuum
dimensions is a failing all-ancilla test.

**Open.** The indicated environment rank is an upper bound. An invariant
change of environment can exploit the action of $S_r$. Minimality and
all environmental ambiguity require separate analysis.
