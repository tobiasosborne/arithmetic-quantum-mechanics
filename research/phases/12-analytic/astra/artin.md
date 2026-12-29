# Can prime overlaps clear the signed ambiguity for all finite images?

## Contract · P12.10 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A construction for every finite Galois
label law over $\mathbb Q$ and every finite-dimensional complex
representation. The marked physical inputs are stated below.
This uses a **paper arithmetic estimate** and classical analytic
continuation facts. It does not import a conclusion about location
or sign of the interior divisor.

**Dependencies.** [P12.1](local.md) at `598a78c`, ⟨1⟩1–8;
[P12.2](response.md) at `7cc7d8b`, ⟨1⟩1–8;
[P12.3](clock.md) at `6ee8c2b`, ⟨1⟩1–7;
[P12.5](gluing.md) at `5697d58`, ⟨1⟩1–9;
[P12.6](theta.md) at `34e470b`, ⟨1⟩6;
[P12.7](overlap.md) at `9604624`, ⟨1⟩1–5;
[P12.8](relative.md) at `abe3adb`, ⟨1⟩1–5;
[P12.9](sign.md) at `4553217`, ⟨1⟩1–5. In particular P12.7
retains [P12.4](stability.md) at `ff281c5`. All are local
proofs pending review.

**External input.** [S3.D](sources.md) at `88f0156`, OpenAI,
[Artin holomorphy and positive interpolation][d], 25 December
2026. Use §2.1, pp. 4–6, (2.1), Lemma 2.1, (2.2), Definition 2.3
p. 6 and Definitions 3.1–3.2 and Proposition 3.4 on pp. 8–9.
These are the meromorphic product of integer powers of primitive
Hecke completions (of order one after removing their endpoint
poles), reflection, endpoint orders, count bound, arithmetic
Frobenius law and the **prime-only** inequality (3.2).
Use the same fixed integral basis and field for all labels, lengths
and lists. In particular the constant and starting threshold of
(3.2) may depend on these fixed data, never on the list length.
I checked the statement and the height, digit and entropy comparison
in §3.3, especially pp. 12–17, including (3.4)–(3.6).
The underlying height construction of its reference [26] is not
reproved here. No use is made of Theorem 1.1, signed explicit
formula Proposition 2.4, Corollary 3.5, Proposition 4.1, or any RH
or holomorphy theorem S1 or S3.S. The paper's method of using
separated intervals motivates the test. [P13.9](../../13-transfer/astra/intervals.md)
at `30f5539` is a comparison using the paper's quadratic
form. The present input ends at the prime overlaps in (3.2).

### Allowed wires

Let $K/\mathbb Q$ be finite Galois with group $G_f$ of size $d$.
Use its oriented places, the Frobenius law and Gaussian normalizations
of P12.7 and the following local return data for a representation
$\rho$ on $V$. Put an invariant Hilbert metric on $V$ by averaging
any positive Hermitian form over the group, unless one is marked.
The operator at $p$ is
$$
 B_{\rho,p}=p^{-1/2}\rho(h_v)|_{V^{I_v}}
$$
for $v$ over $p$, $I_v$ inertia and $h_v$ an arithmetic lift, including
at ramification. The archimedean pulses have $\lambda=1$ and
$b=1/2$ or $3/2$ on the $+1$ and $-1$ eigenspaces of complex
conjugation. There is one pulse per basis direction; a zero-dimensional
representation uses the separate empty record. These are marked
instances of GlobalField.measures and Matching.local of
[INTERFACES](../../../INTERFACES.md) at `c5b5d92`. Recovery from
anonymous inputs is an assumption on any upstream application.
The construction sees neither the Artin conductor $N_\rho$ nor
the number $r_\rho$ of invariant dimensions as boundary inputs.
They occur below in the mathematical comparison.

## Result and proof · P12.10

**Inputs.** The above actual finite group representation data and
the specified external estimates, for every irreducible type of this
same finite extension.

**Output.** The raw pulse of P12.5 passes the gluing criterion. Its
minimal data are
$$
 Q=N_\rho,\qquad P(z)=(z^2-1/4)^{r_\rho},\qquad
 r_\rho=\dim V^{G_f}.
$$
The physical return $X$ is entire, has no gain, and gives
$W(f^\dagger*g)=\langle\Psi(f),\Psi(g)\rangle_{\rm HS}$ for
all $f,g\in\mathcal D$, with **all** the local and polar terms
of P12.1. The clock, multiplicity, state and regulator assertions
are P12.2–3. Independently of its eventual comparison, the device
uses only the given finite comparisons, Gaussian pulses, gluing and
their variations. The proof of signs uses the fixed schedule of
P12.9. The conclusion for formal differences remains signed.

**⟨1⟩1.** Each irreducible type has a mathematical comparison of
type M in P12.8 with the stated local returns.

**Proof.** Write $s=1/2+z$ and $\Lambda_\rho$ for S3.D's
completion. Compare
$$
 Z_\rho(z)=N_\rho^{-1/4}(z^2-1/4)^{r_\rho}\Lambda_\rho(1/2+z).
$$

> **⟨2⟩1.** The right symbol, conductor and net boundary record
> are precisely P12.1 with the displayed parameters.
>
> **Proof.** By S3.D §2.1 p. 4 the finite determinant uses
> $p^{-s}$ on $V^{I_v}$. A lift normalizes inertia and two lifts
> differ by inertia, so restriction is well-defined and independent
> of that choice. Moving $v$ conjugates the operator. Its norm
> is bounded by $p^{-1/2}$. P12.6 ⟨1⟩1 gives the required convergence
> after multiplying the bound by $\dim V$. The gamma shifts of
> that section are $s,s+1$. The inverse fourth root in $Z_\rho$
> leaves precisely $N_\rho^{z/2}$. The invariant dimension is one
> for the trivial type and zero otherwise by irreducibility.
>
> **⟨2⟩2.** $Z_\rho$ is a meromorphic ratio of finite-growth entire
> functions satisfying G2 as a meromorphic identity.
>
> **Proof.** Use the integer-power product and the order-one
> pole-cleared factors in S3.D §2.1 p. 5. Move negative powers
> to the denominator, retaining any endpoint polynomials on the
> appropriate side. The two products have logarithmic upper
> bound $O((1+|z|)^2)$ by order one and finitely many factors.
> Equation (2.1) there gives reflection with a constant phase
> because $\Lambda_{\bar\rho}(\bar s)=\overline{\Lambda_\rho(s)}$
> and the endpoint polynomial is real and even in $z$.
> These auxiliary arms are needed for proof only. If represented
> as measurements, their entire amplitudes are compact limits of
> Taylor polynomials at a common point of right convergence:
> calculate derivatives there from the factors and their right
> series on a surrounding disk, then use the entire Taylor series.
> This auxiliary implementation would require the integer-power
> factorization. The final raw pulse will not.
>
> **⟨2⟩3.** The signed order measure has no points outside the
> open strip $|\Re z|<1/2$, and its total variation per unit
> height is $O_K(\log(2+|y|))$.
>
> **Proof.** Apply S3.D Lemma 2.1 pp. 5–6 with this $K/\mathbb Q$
> and all its ramified factors, then cancel its exact simple poles
> of the trivial type by $z^2-1/4$. The lemma's count is on the
> distinct divisor points with absolute signed orders. Reindex
> by $z=s-1/2$.
>
> **⟨2⟩QED.** The meromorphic analytic hypotheses used in P12.8
> ⟨1⟩2–5 hold. Its conclusions for the signed measure and local
> contour require no effective preparation of the auxiliary arms.

**⟨1⟩2.** Each such signed return already has zero net gain.

**Proof.** P12.7 ⟨1⟩1–5 applies by P12.8 ⟨1⟩5. Take
$u=\chi_\rho$. The mean is $r_\rho$ by averaging, the unramified
trace is constant on conjugacy classes, and the finitely many
exceptions satisfy the required bound by ⟨1⟩1 / ⟨2⟩1.
There are no boundary singularities by ⟨1⟩1 / ⟨2⟩3.
The arithmetic input here uses only the single moving interval.
Write $n_{\rho,y}$ for the signed orders at $z=iy$. Conjugate
types have equal orders at opposite frequencies by the conjugation
identity of ⟨1⟩1 / ⟨2⟩2. The trivial type at $y=0$ has order
zero by P12.6 ⟨1⟩6 and uniqueness from the identical right symbol.

**⟨1⟩3.** The closed readings recover the prime label probability
by
$$
 \frac1d\sum_\rho\overline{\chi_\rho(g)}
           \chi_\rho(h)=\Pr[U h U^{-1}=g]
$$
for uniform $U\in G_f$.

**Proof.** The characters are orthonormal by P12.9 ⟨1⟩4 / ⟨2⟩2.
For completeness, if a class function $a$ is perpendicular to
every character, $\sum_g a(g)\rho(g^{-1})$ commutes with each
irreducible action and has trace zero, so is zero by that step's
scalar argument. Every finite unitary representation splits into
irreducibles by taking a minimal nonzero invariant space and its
invariant orthogonal complement, then inducting on dimension.
Apply this to the regular representation and evaluate the vanishing
sum on the basis vector at 1. Its coordinates are the values of
$a$, so $a=0$. Character expansion of a class indicator, or of
the uniform probability mass on the class of $h$, gives the formula.
In particular for $h=h_v^n$ at an unramified prime this is
$\pi_{p,n}(g)$, by the label law in S3.D Definition 2.3.

**⟨1⟩4.** For every list used in P12.9 with $i_0$ sufficiently
large, the separated-interval inequality controls the corresponding
two-point reading, with a summable error in the separation.

**Proof.** Use S3.D Proposition 3.4 on all moving positions $t_i$
of the list, retaining the notation of P12.9. Put $m_i=b_i e^{t_i/2}$.
For large $i_0$, $t_i^3\le e^{t_i/2}/(4t_i)\le m_i
\le3 e^{t_i/2}/t_i\le 2 e^{t_i/2}$ and these are powers of two.
Gaps exceed 4. Thus the proposition supplies its common $D_0$
and enlarged intervals $I_i=1_{(1-\theta_i,3/2+\theta_i)}$
with $0<\theta_i<e^{-5t_i}$. Keep those enlargements.

> **⟨2⟩1.** Put $f_i(x)=e^{-x/2}I_i(e^x)$ and
> $f_0(x)=e^{-x/2}D_0(e^x)$, $t_0=0$, $b_0=1$, $g_0=1$.
> For $j<i$ let
> $k_{ji}=\tau_{t_i-t_j}(f_j^\dagger*f_i)$.
> Its support lies strictly to the right of zero, with a common
> positive distance and bounded width.
>
> **Proof.** The unshifted moving supports have length less than
> $\log 2$ and lie in a fixed small neighborhood of
> $[0,\log(3/2)]$. The gaps exceed 4. The anchor support is fixed
> compact, so increase $i_0$ to include its distance. All these
> tests have uniformly bounded suprema and $L^1$ norms.
>
> **⟨2⟩2.** On this correlation the signed local formula is
> $$
> W_\rho(k_{ji})=\sum_y n_{\rho,y}
>     e^{iy(t_i-t_j)}\overline{F_{f_j}(iy)} F_{f_i}(iy).
> $$
>
> **Proof.** First convolve each $f$ with a nonnegative smooth
> unit-mass approximation to the identity of small support.
> P12.8 ⟨1⟩4 applies to the resulting smooth tests. The
> correlations converge uniformly since the factors have bounded
> suprema and converge in $L^1$ (for these intervals by direct
> integration over shifted endpoints). They remain off the origin.
> On this region all local terms are finite atomic sums or
> locally integrable kernels by P12.7 ⟨1⟩3. Each interval
> transform is bounded by $C/(1+|y|)$ uniformly by integrating
> the exponential, with the same bound after smoothing since
> the smoothing multiplier has modulus at most one. The count
> in ⟨1⟩1 / ⟨2⟩3 permits dominated summation. The limiting
> correlation identity is P12.1 ⟨1⟩1 for these integrable
> factors, by the same change of variables.
>
> **⟨2⟩3.** For $g=g_i g_j^{-1}$ and $D=t_i-t_j$ the prime
> inequality uses the term
> $$
> \frac{P_{ji}/d-C_{ji}}{b_j b_i}
>   =\frac1d\sum_\rho\overline{\chi_\rho(g)}W_\rho(k_{ji})
>     +O_K(e^{-D/2}).
> $$
>
> **Proof.** In S3.D Definition 3.2 substitute
> $e^{-x/2}D_i(e^x)=b_i f_i(x-t_i)$, as in P12.7
> ⟨1⟩1 / ⟨2⟩3, now for both profiles. The two endpoint
> evaluations give $P_{ji}/(b_j b_i)$ for the trivial type
> only. By ⟨1⟩3 the unramified terms give exactly the negative
> overlap because $g_i=h g_j$ means $h=g_i g_j^{-1}$.
> The real gamma terms in P12.7 ⟨1⟩3 are $O_K(e^{-D/2})$
> on the translated supports by $b=1/2$ or $3/2$, $\lambda=1$.
> The conductor term is zero there. At each ramified prime
> only boundedly many $n$ satisfy $n\log p=D+O(1)$ and each
> $p^{-n/2}=O(e^{-D/2})$. The number of types and ramified
> primes is fixed, so the error is uniform in the list and labels.
>
> **⟨2⟩QED.** The total error after multiplying back by $b_i b_j$
> over moving pairs is $O(\sum b_i^2)$ by
> $2b_i b_j\le b_i^2+b_j^2$ and geometric summation over the
> gaps at each index. The anchor errors are also bounded. The
> anchor main terms are $O_K(\sum b_i)$ by ⟨2⟩2 and absolute
> summability. They are $O_K(A_N)$ in P12.9 notation.

**⟨1⟩5.** The list test in P12.9 holds for
$c_{\rho,y}=n_{\rho,y}|F_f(iy)|^2$ with
$f(x)=e^{-x/2}1_{(1,3/2)}(e^x)$.

**Proof.** The expanded profiles cannot be shrunk with a naive
bound on the raw pole terms. We replace them only in the bounded
formula of ⟨1⟩4 / ⟨2⟩2.

> **⟨2⟩1.** Each replacement there costs at most
> $\delta_j+\delta_i$ in the moving two-point reading, uniformly
> over all labels and separations, for some $\delta_j\to0$.
>
> **Proof.** $|F_{f_j}(iy)-F_f(iy)|\le C e^{-5t_j}$ by the
> lengths of the two removed end pieces, and is also at most
> $2C/(1+|y|)$ by ⟨1⟩4 / ⟨2⟩2. Split the product difference
> into two differences times the other factor. For example take
> $\delta_j=C'\sum_{\rho,y}|n_{\rho,y}|
>  \min(e^{-5t_j},(1+|y|)^{-1})/(1+|y|)$ with $C'$ large
> enough for all character and profile bounds. The dominating
> series converges by ⟨1⟩1 / ⟨2⟩3.
>
> **⟨2⟩2.** The cumulative replacement cost is $o(A_N^2)$.
>
> **Proof.** It is bounded by
> $(\sum_i b_i)(\sum_j b_j\delta_j)$.
> The first factor is at most $3A_N$. The second is $o(A_N)$
> by separating a fixed finite prefix and making the tail
> supremum of $\delta_j$ arbitrarily small.
>
> **⟨2⟩QED.** S3.D (3.2) allows loss
> $C(1+\sum_i t_i b_i^2)=O(1+A_N)$, uniformly even when the
> enlargements depend on the weights. Combine ⟨1⟩4 and
> ⟨2⟩1–2. The remaining moving sum is precisely P12.9's $Q_N$
> and has the claimed lower bound. This uses neither a common
> spectral cutoff nor list-dependent control frequencies.

**⟨1⟩6.** Every $n_{\rho,y}$ is nonnegative.

**Proof.** The coefficients of ⟨1⟩5 are real, absolutely summable
by ⟨1⟩1 / ⟨2⟩3, conjugation symmetric with absent trivial constant
by ⟨1⟩2, and satisfy the required list estimate by ⟨1⟩5. P12.9
⟨1⟩1–5 gives $c_{\rho,y}\ge0$. Since
$F_f(iy)=((3/2)^{iy-1/2}-1)/(iy-1/2)$ is nonzero for every real
$y$, the same follows for the order. The randomization in that
proof applies after the uniform deterministic estimate. It is
not an average over the arithmetic definition of $W_\rho$.

**⟨1⟩7.** Each $Z_\rho$ is now an entire G return for the
original data, with minimal boundary list.

**Proof.** By ⟨1⟩1,2,6 the meromorphic function has no remaining
poles and is nonzero at the two cleared endpoints. G2 and the
right symbol are already verified. Entireness of a quotient
requires a check of its growth.

> **⟨2⟩1.** If the auxiliary arms in ⟨1⟩1 / ⟨2⟩2 are $X,Y$,
> the integral of $\log^+|Z_\rho|$ on a disk of radius $R\ge1$
> about 0 is $O_K(R^4)$.
>
> **Proof.** Almost everywhere this function is bounded by
> $\log^+|X|+\log^-|Y|$. Apply the growth of $X$ and the local
> logarithm estimate in P12.2 ⟨1⟩2–3 to $Y$ with $p=2$.
>
> **⟨2⟩2.** $\log^+|Z_\rho(z)|=O_K((1+|z|)^2)$.
>
> **Proof.** The log modulus of an entire return is at most its
> disk mean. This follows by the nondecreasing circle means
> of P12.2 ⟨1⟩2 / ⟨2⟩1 applied first to the regularized logarithm
> on that disk, then by local $L^1$ convergence (or factorization
> at its finitely many roots). No global growth is needed for
> this local argument. Replace the integrand by its positive
> part, center at $z$ with radius $1+|z|$, and use ⟨2⟩1 on
> radius $1+2|z|$. Divide by the area of the first disk.
>
> **⟨2⟩QED.** The required growth follows. Minimality at both
> endpoints follows from ⟨1⟩1 / ⟨2⟩3 and P12.5 ⟨1⟩6–8.

**⟨1⟩8.** All actual representations have the asserted physical
model.

**Proof.** Split a nonzero representation orthogonally as in
⟨1⟩3. Inertia averaging and the two parity projections split
with it. Thus the raw determinant and gamma products multiply.
For the conductor use the sum of recovered displacements on the
pieces. Multiplication of the $Z_\rho$ gives an entire G return
for the sum, with endpoints still nonzero and with orders
adding. P12.5 ⟨1⟩5–9 proves the **single** raw pulse on the original
unsplit data passes and has exactly that displacement and minimal
polynomial. This also characterizes the multiplicative conductor
in the completion convention of S3.D §2.1: on the irreducibles
⟨1⟩1 / ⟨2⟩1 fixes $N_\rho$ and on direct sums the exponents
add by additivity of dimensions of all inertia fixed spaces.
Step ⟨1⟩2 allows only zero gain. Apply P12.2 ⟨1⟩1–8 and P12.3
⟨1⟩1–7 to the resulting **raw** pulse. The empty representation
has product 1, $P=1,Q=1$, zero measure and the zero physical space
as in P12.3 ⟨1⟩6.

**⟨1⟩QED.** Steps ⟨1⟩1–2 establish the signed comparison,
⟨1⟩3–6 force its signs from the arithmetic estimates, and
⟨1⟩7–8 give actual inputs to the two-state construction.
No spectral evaluation or knowledge of the sign argument enters
the rule for that apparatus. The result retains the meromorphic
and arithmetic inputs of the contract.

## Laws and remaining costs

Conjugating all transport maps by a single unitary conjugates
inertia and parity projections and the restricted returns. Changing
arithmetic Frobenius by inertia acts trivially on the restricted
wire. The product of two such changes also acts trivially. All
closed readings, the raw pulse and the marked ray model hence
agree by P12.1, P12.3 and P12.5. Orthogonal sum of representations
adds the local terms, while the labels on repeated states of a
combined pulse do not remember the original summands. A natural
map for noninvertible intertwiners needs those open summand wires.
A separate transfer law must account for that distinction.

**Diagnostic.** Taking the negative of a nonzero order channel
reverses an observed sign in P12.9. Its putative moving-list lower
bound would fail, even though its two-interval growth estimate
after localization still holds. Zero gain alone is not a sign
proof. For a virtual representation use P12.8.

**Open.** The arithmetic input S3.D (3.2) is much stronger than
having a separately positive quantum return at each place. The
argument uses its uniformity and the actual joint Galois labels.
Deriving its height comparisons directly from the phase's anonymous
operational resources is not part of this proof.

[d]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf
