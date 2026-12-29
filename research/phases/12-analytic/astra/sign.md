# Can fixed schedules detect a pole using nonnegative labels?

## Contract · P12.9 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A sign test for a localized signed
comparison in `P12.analytic@1`. Depends on no phase theorem.
Motivation and comparisons only: [S3.D](sources.md) at `88f0156`,
pp. 2–3, 19–21, and [P13.5](../../13-transfer/astra/estimates.md)
at `a95b4ea`. The device below uses no times selected for
return to a list of phases. The same schedule works for every
countable set of real frequencies. Its controls are external real
frequencies and finite-group representations, with ordinary classical
randomization of admissible settings. The input inequality is tested
only on those settings.

### Data and cost

Let $G_f$ be a finite group of order $d$. Take a full unitary
irreducible family $\rho$, dimension $d_\rho$, character $\chi_\rho$.
Include the trivial type $\mathbf1$. Write $\bar\rho$ for the
conjugate type up to unitary equivalence. Suppose real coefficients
$c_{\rho,y}$ on $\widehat G_f\times\mathbb R$ are absolutely summable
(counting measure), satisfy $c_{\bar\rho,-y}=c_{\rho,y}$ and
$c_{\mathbf1,0}=0$. They may be unknown. Define the real closed
response
$$
 V_g(t)=\frac{1}{d}\sum_{\rho,y}
        c_{\rho,y}\overline{\chi_\rho(g)} e^{iyt}.
$$
The symmetry pairs conjugate summands. Use $t_i=4i+\sqrt i$,
$i_0\le i\le N$, $i_0\ge1$ fixed and sufficiently large. Write
$A_N=\sum_{i=i_0}^N1/t_i$. Allowed positive weights are
$b_i=2^{k_i}e^{-t_i/2}$ with $1/(4t_i)\le b_i\le3/t_i$ and
$k_i$ nonnegative integers. Labels $g_i$ take values in $G_f$.
For these records put
$$
 Q_N=\sum_{i_0\le j<i\le N} b_i b_j V_{g_i g_j^{-1}}(t_i-t_j).
$$

## Result and proof · P12.9

**Inputs.** The above data and settings. The analytic input is the
Fourier expansion for purposes of comparison. The apparatus needs
only $V$, or readings equivalent up to $o(A_N^2)$ in $Q_N$ uniformly
over the admitted settings.

**Output.** All $c_{\rho,y}\ge0$ if and only if $Q_N\ge-o(A_N^2)$
uniformly. In fact it suffices to bound its expectation from below
by $-o(A_N^2)$ for each family of independent settings specified in
⟨1⟩3. Each such normalized expectation converges to an explicit
positive multiple of the requested coefficient (or zero for
$(\mathbf1,0)$). The same holds with one fixed threshold $i_0$
per target. In particular a total loss
$O(1+\sum t_i b_i^2)$ is admissible. A negative limiting coefficient
gives violated settings for every sufficiently long list.

**⟨1⟩1.** The schedule separates every pair of real frequencies:
$$
 \frac1{A_N}\sum_{i=i_0}^N e^{i\lambda t_i}/t_i
 \longrightarrow 1_{\lambda=0}.
$$
In exponentials $i$ multiplying a real phase denotes the imaginary
unit, distinct from the index. Below use $j$ as summation index.

**Proof.** $4j\le t_j\le5j$, so $A_N$ diverges and at zero the
ratio is one. Fix $\lambda\ne0$.

> **⟨2⟩1.** When $e^{4i\lambda}\ne1$ the numerator is bounded.
>
> **Proof.** The geometric partial sums of $e^{4i\lambda j}$
> are bounded. The weights $e^{i\lambda\sqrt j}/t_j$ tend to
> zero with summable successive differences, bounded by
> $C_\lambda(j^{-3/2}+j^{-2})$ by differentiation. Summation
> by parts proves the claim.
>
> **⟨2⟩2.** When $e^{4i\lambda}=1$ the numerator is also bounded.
>
> **Proof.** Replace $1/t_j$ by $1/(4j)$ with summable error
> $O(j^{-3/2})$. The sum of $e^{i\lambda\sqrt j}/j$ differs
> from its integral by a bounded amount because the derivative
> is absolutely integrable on $[1,\infty)$. Substitution $x=u^2$
> in that integral gives $2\int e^{i\lambda u}du/u$, bounded
> by integration by parts.
>
> **⟨2⟩QED.** Both numerators divided by the diverging $A_N$
> tend to zero. No parameter of the schedule uses $\lambda$.

**⟨1⟩2.** Completing the list by the diagonal gives
$$
 2 Q_N+\sum_j b_j^2 V_1(0)
   =\frac1d\sum_{\rho,y} c_{\rho,y}
       \left\|\sum_j b_j e^{iyt_j}\overline{\rho(g_j)}
       \right\|_{\rm HS}^2 .
$$

**Proof.** Expand each squared norm. Unitarity gives cross trace
$\overline{\chi_\rho(g_i g_j^{-1})}$ for indices $i,j$.
The two triangles agree because $V_{g^{-1}}(-t)=\overline{V_g(t)}$
and the readings are real. Absolute convergence justifies summation.
The diagonal has magnitude $O(\sum_j t_j^{-2})=O(1)$. Thus
nonnegative coefficients imply the lower bound.

**⟨1⟩3.** For any prescribed type $\sigma$ and real $\xi$ one
can generate independent labels and allowed weights with conditional
means
$$
 \mathbb E[b_j\mid g_j=g]=w_g(t_j)/t_j,\qquad
 w_g(t)=1+\frac{\Re(\chi_\sigma(g)e^{-i\xi t})}{2d_\sigma},
$$
where $g_j$ is uniform.

**Proof.** $1/2\le w_g\le3/2$ by the trace bound on a unitary.
The two successive powers of two bracketing
$e^{t_j/2} w_g(t_j)/t_j$ have integral nonnegative exponents
for large $i_0$. Multiplying back by $e^{-t_j/2}$ places them
in the required range. Randomly select the two with the affine
probabilities giving the prescribed mean, taking a deterministic
choice if already exact. Use independent samples across indices.

**⟨1⟩4.** For these measurements
$$
 \lim_{N\to\infty}\frac{2\mathbb E Q_N}{A_N^2}
 =\frac1d\sum_{\rho,y} c_{\rho,y}\,d_\rho\, m_{\rho,y}^2 ,
$$
where
$$
 m_{\rho,y}=1_{\rho=\mathbf1,\,y=0}
 +\frac{1_{\rho=\sigma,\,y=\xi}+
          1_{\rho=\bar\sigma,\,y=-\xi}}{4d_\sigma d_\rho}.
$$

**Proof.** Put $B_{\rho,y,j}=b_j e^{iyt_j}\overline{\rho(g_j)}$.

> **⟨2⟩1.** The expectation of the squared norm in ⟨1⟩2
> differs from $\|\sum_j\mathbb E B_{\rho,y,j}\|_{\rm HS}^2$
> by at most $9d_\rho\sum_j1/t_j^2$.
>
> **Proof.** Independence equates the off-diagonal terms.
> The diagonal difference is the sum of variances bounded by
> the second moments, each at most $9d_\rho/t_j^2$.
>
> **⟨2⟩2.** The two group averages
> $d^{-1}\sum_g\overline{\rho(g)}$ and
> $d^{-1}\sum_g\chi_\sigma(g)\overline{\rho(g)}$
> equal $1_{\rho=\mathbf1}I$ and $1_{\rho=\sigma}I/d_\rho$.
>
> **Proof.** The first is the projection onto invariant vectors
> by reindexing multiplication. The second commutes with the
> irreducible action by conjugation invariance. A commuting
> complex matrix is scalar since any eigenspace is invariant.
> Its trace is the dimension of invariants of
> $\sigma\otimes\bar\rho$ by the first averaging argument.
> Identify this tensor product with maps from $\rho$ to
> $\sigma$ using the unitary inner product. An intertwiner is
> either zero or invertible by its kernel and image. Two
> invertible ones differ by a scalar by the eigenspace argument.
> Thus that dimension is $1_{\rho=\sigma}$.
>
> **⟨2⟩3.** $\sum_j\mathbb E B_{\rho,y,j}/A_N$ converges to
> $m_{\rho,y}I$.
>
> **Proof.** Expand the real part in $w_g$ as half the sum
> with its conjugate. Apply ⟨2⟩2 also to $\bar\sigma$ and
> then ⟨1⟩1 at $y$, $y-\xi$ and $y+\xi$.
>
> **⟨2⟩QED.** The normalized squared norms are at most
> $9d_\rho$ by the triangle bound. Use absolute summability,
> bounded dimensions, ⟨2⟩1–3 and the negligible diagonal in
> ⟨1⟩2 to pass the limit through the series.

**⟨1⟩5.** The resulting sign condition is exact.

**Proof.** Unless the target is $(\mathbf1,0)$, the constant term
in $m$ is on a different block with zero coefficient. Only the
target and its conjugate can remain. They have equal coefficients
and strictly positive squared weights, including when both indicators
refer to the same block. Thus the limit in ⟨1⟩4 is a strictly
positive multiple of $c_{\sigma,\xi}$. The invariant zero frequency
is zero by assumption. A negative expectation attained at finite
$N$ requires at least one negative setting in its finite support,
and a strictly negative normalized limit forces a violation of any
uniform $o(A_N^2)$ lower error at each large $N$.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give both directions and the measurement
of each coefficient. Since $\sum_j t_j b_j^2\le9 A_N$, the stated
quadratic loss vanishes after normalization.

## Laws and failure tests

Unitary conjugation on the representation wires leaves the label weights
unchanged and conjugates the squared-norm calculation. Simultaneously
changing every label by right multiplication does not change $g_i g_j^{-1}$.
Two successive such changes multiply in order. All group relabellings
intertwining characters act by the same permutation on the test family.
The coherent Fourier factor uses a marked real clock. It accumulates
multiplicatively under successive delays. The measurement of $Q_N$
is an ordinary expectation of real readings, not a Born probability.
The proof gives a limiting criterion, with no stopping time for unknown
small or nearly coincident frequencies.

**Diagnostic.** Omitting $\sqrt j$ aliases all multiples of $\pi/2$
to zero and invalidates ⟨1⟩1. A strictly positive invariant coefficient
at zero would contribute even when testing a different type, since
nonnegative markings have a nonnegative constant component. The
cancellation of this component in ⟨1⟩5 needs the explicit hypothesis.
