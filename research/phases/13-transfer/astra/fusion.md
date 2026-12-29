# Can fusion be used as the inner product?

**P13.19–21 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the completed finite-image application, the exact obstruction
to the tensor-pair prescription and its replacement in P13.transfer@1.
This study uses **full** local factors. The conductor and completion
here are additional to the Lean statements of S.T.

## P13.19 · Source-to-distribution theorem

**Inputs.** Take a finite-image unitary complex Galois representation
$V$ over an embedded number field $K$. Write $s=1/2+z$. At finite
places use [P13.4, 427e27d](euler.md). For the archimedean completion
use [D §2.1, pp. 4–6, (2.1) and Lemma 2.1][d], at the pin in
[the ledger, 4ee6c4e](sources.md). Specifically take the meromorphic
completion by induction to $\mathbb Q$, its conjugation and reflection
formulas, its expression by signed products of primitive finite-order
Hecke completions of order one after removing their poles, and the
boundary orders there. These are mathematical inputs, separate from
the five checked A signatures and from S.T. The proof of positivity
uses S.T via P13.4. Alternatively one may substitute the estimate
route [P13.9 at 30f5539](intervals.md) on the induced constituents
in place of S.T's conclusion in the strip.

**Output.** Let $n=[K:\mathbb Q]\dim V$, $r=\dim V^{G_K}$ where
$G_K$ is the absolute Galois group. On the induction to $\mathbb Q$
let $n_+,n_-$ be the dimensions for conjugation eigenvalues $\pm1$,
and $N$ its Artin conductor. Thus $n_++n_-=n$.
The input to [P13.16 at d1e4ecc](formula.md) for
$$
X_V(z)=[s(s-1)]^r N^{s/2}
 \Gamma_{\mathbb R}(s)^{n_+}\Gamma_{\mathbb R}(s+1)^{n_-}
 L_K(s,V) \tag{1}
$$
has $a=\tfrac12\log N$, $b=1/2,3/2$ with slopes one and exponents
$n_+,n_-$, endpoints $\pm1/2$ of weight $r$ each, and
$B_v=(Nv)^{-1/2}A_v$, $\ell_v=\log Nv$, exponent one.
The corrected local functional in P13.16 (3) is the time trace
$\Theta_{H_K,V}$ in [P13.13 at ca9a060](tower.md), on **all**
smooth compact tests. It recovers the open tower up to exactly the
gauge in P13.12 when all levels and probes are supplied.
The quotient of two such completions uses signed subtraction throughout.

**⟨1⟩1.** The product and growth hypotheses of P13.16 hold.

**Proof.** $V$ factors through a finite Galois extension $L/K$.
Take a common finite Galois overfield over $\mathbb Q$ and inflate.
Induction preserves its product by [P13.10 ⟨1⟩1 at 0b985fa](growth.md).
There are at most $[K:\mathbb Q]$ primes over a rational $p$:
the Chinese remainder map from $\mathcal O_K/p$ onto the product
of their residue fields bounds the sum of residue degrees by
$\dim_{\mathbb F_p}\mathcal O_K/p=[K:\mathbb Q]$.
Each $Nv$ is $p^{f_v}$ with $1\le f_v\le [K:\mathbb Q]$.
Every nonzero centered eigenvalue has modulus $(Nv)^{-1/2}$
by P13.4 ⟨1⟩4, so the summability in P13.16 holds at $r_0=1$
by comparison with $\sum_{n\ge2}n^{-3/2}$. The normalized polynomial
and exponential constants follow by substitution into (1).
The product of signed powers of pole-cleared Hecke completions from
D p. 5 is a quotient of entire finite-order functions, since multiplying
finitely many numerators and denominators adds their log growth and
the endpoint factors are rational. This verifies the continuation
and growth hypothesis. D (2.1) combines conjugate duality and reflection
to give the required sharp identity. Products and inverses preserve it.

**⟨1⟩2.** The divisor of (1) consists exactly of the strip orders in
P13.13.

**Proof.** The gamma factors are holomorphic and nonzero on the open
strip by the gamma proof of P13.16 ⟨1⟩2. D Lemma 2.1 gives only the
two trivial-type poles outside it. The trivial multiplicity after
induction is $r$ since a fixed coset vector is determined by its
component on the identity coset, which must be invariant under
the inducing subgroup. Thus both endpoints are cleared exactly.
Inside, P13.4 ⟨1⟩5 gives nonnegative localized orders.
For the alternative route, P13.9 supplies the same conclusion for
each irreducible induced constituent over $\mathbb Q$. In that route
use the elementary character induction and Euler-product equality of
P13.10 ⟨1⟩1 on $\Re s>1$ and D for analytic continuation.
Neither D's final positivity conclusion nor S.T is then needed for
localization or signs.

**⟨1⟩3.** For a virtual representation use the quotient, the net
orders and the signed local terms.

**Proof.** The finite return is computed on an actual representation
before each subtraction. All gamma parameters and invariant dimensions
add on direct sums. The conductor multiplies, equivalently define
the completion on irreducible constituents by their product in D §2.1.
Changing a presentation by adding a common summand cancels on both
sides. Equation (4) of P13.16 and step 2 now give the trace equality
for actual probes and its difference for virtual ones. P13.12–13
apply to the full family of actual readings. For the arithmetic trace
law one can alternatively verify the growth needed there by the
count of P13.10.

**⟨1⟩QED.** The formula is normalized by the conductor of the
**induction**, including the discriminant of the base. Supplying the
conductor, or an equivalent calibration, is essential to this version.
The comparison with P12 uses the whole corrected functional and no
choice of zeros to evaluate its local side.

## P13.20 · Equal-degree rigidity

**Inputs.** Finite lists of actual finite-image probes over possibly
different number fields. Let $B,C$ be their direct sums after induction
to $\mathbb Q$ and inflation to a common finite Galois group $G$.
Suppose $\dim B=\dim C$. Use P13.19 and
[P13.18 v1, 76eb2e4](rigidity.md). For finite ramification use
[S, Frobenius 72–79][ram], giving trivial inertia away from rational
primes dividing the discriminant of the common top field.

**Output.** The following conditions are equivalent.

1. Outside some finite exception set, the order of the completion of
   $B$ is at least that of $C$ at every ordinate.
2. On some finite evaluation mask the difference of the two gluing
   forms has finite negative index.
3. The induced representations $B,C$ are isomorphic.

If the conditions fail, both differences of orders are strictly
positive at infinitely many distinct ordinates in their respective
directions. The gluing forms have infinite positive and negative
indices after **every** finite mask. No simple-zero assumption or
independence of zero ordinates is made.

**⟨1⟩1.** Conditions 1 and 2 are equivalent.

**Proof.** By P13.19 both orders are supported on the line. The net
weight is their difference. P13.1 ⟨1⟩4 and P13.2 at e016f51 give
one negative scalar direction for each negative net weight outside
the finite mask. Removing or restoring finitely many points preserves
finiteness of this index.

**⟨1⟩2.** Condition 1 implies equality of the rational Euler factors.

**Proof.** Apply P13.18 to $X_B/X_C$. P13.19 verifies its hypotheses
including finite order and strict contraction. Equal dimension gives
degree zero. Condition 1 says this quotient has at most finitely many
poles, since both completions have already been cleared. The bases are
$\log p$ and independent over $\mathbb Q$. Hence each rational Euler
factor cancels.

**⟨1⟩3.** Equality of all those factors implies $\chi_B=\chi_C$.

**Proof.** Here is a pole test that avoids assuming a separate density
theorem. Put $x=\chi_B-\chi_C$ and $y=\bar x x$ in the virtual
character ring.

> **⟨2⟩1.** At every unramified prime and each $j\ge1$,
> $x(\phi_p^j)=0$.
>
> **Proof.** The two equal polynomials determine all the power traces
> by the geometric-series log derivative in P13.4 ⟨1⟩4. Inertia is
> trivial there.
>
> **⟨2⟩2.** The uncompleted virtual Euler product for $y$ has
> order zero at 1.
>
> **Proof.** Expand $y$ as a difference of actual tensor products.
> Its unramified power traces vanish by step 1 and tensor
> multiplicativity of trace. Thus their local rational functions are
> identically one by taking the log series at zero. There are finitely
> many other primes by [S, Frobenius 72–79][ram]. Every remaining
> factor is analytic and nonzero at 1 by P13.4. Equality on
> $\Re s>1$ and continuation prove the assertion.
>
> **⟨2⟩3.** That order is $-|G|^{-1}\sum_{g\in G}|x(g)|^2$.
>
> **Proof.** By S.T or the endpoint assertion of D §2.1 the order
> at 1 on an actual representation is minus its dimension of
> invariants. Averaging over $G$ is the orthogonal projection onto
> invariants, whose trace is that dimension. Subtract on virtual
> products.
>
> **⟨2⟩QED.** Steps 2–3 force $x=0$ pointwise. Averaging a metric
> and using the orthogonality computation of P13.9 ⟨1⟩2 / ⟨2⟩2
> (elementary calculation only) identifies all irreducible
> multiplicities, giving condition 3.

**⟨1⟩QED.** Isomorphic representations give identical products and
orders by P13.19. Swapping $B,C$ proves the two infinite assertions.
For probes over the same base different from $\mathbb Q$, it is
**induced** equivalence that is detected. Conjugate fields and other
arithmetically equivalent fields can agree as scalar readings.

## P13.21 · Exact obstruction to tensor-pair gluing

**Inputs.** Fix $K$, and take any family of finite-image unitary
$G_K$-probes $V_i$. Work with arbitrary finite sublists. For each
pair prescribe the proposed gluing
$$
B_{ij}(f,g)=\Theta_{H_K,\,V_i^\vee\otimes V_j}(f^**g), \tag{2}
$$
with any common finite evaluation masks. Ask for vectors linear in
the tests, in a single Hilbert space, with these cross inner products.
Use P13.19–20. The zero object is allowed.

**Output.** This is possible exactly when all nonzero characters of
the probes are positive rational multiples of one character. Otherwise
some **real** linear combination of just two labels gives a scalar
form with both indices infinite. This obstruction also holds if the
pairings are tested only after removing any fixed finite set of
spectral or polar evaluations.

**⟨1⟩1.** Proportional characters suffice.

**Proof.** Choose any nonzero probe $V_0$ among the family. Write
$\chi_i=c_i\chi_0$ with $c_i=\dim V_i/\dim V_0\ge0$. If all vanish,
use zero spaces. Characters of tensor pairs are
$c_ic_j|\chi_0|^2$. Clearing denominators identifies the corresponding
direct sums by character orthogonality. By additivity (2) is
$c_i c_j$ times the positive gluing for $V_0^\vee\otimes V_0$,
so use its marked vectors multiplied by $c_i$.

**⟨1⟩2.** If $\chi_i,\chi_j$ are nonzero and nonproportional, put
$x=(\dim V_j)\chi_i-(\dim V_i)\chi_j$. Its dimension is zero and
$x$ is nonzero. The proposed scalar gluing on that combination is
the signed reading for $y=\bar x x$.

**Proof.** Distribute (2) bilinearly in the real coefficients.
The tensor product characters multiply and duality conjugates them.
The resulting object is a virtual difference of two actual probes of
equal dimension.

**⟨1⟩3.** Its induction to $\mathbb Q$ is a nonzero virtual character.

**Proof.** Choose a common finite quotient through which both probes
factor, inside a Galois overfield over $\mathbb Q$. The average of
$y$ over the inducing subgroup is strictly positive by the sum of
squares. The average of its induction is the same by the coset
calculation P13.10 ⟨1⟩1 / ⟨2⟩2. Its virtual dimension remains zero.

**⟨1⟩QED.** P13.20 applied to the two induced summands gives the
infinite indices. In a joint Hilbert Gram the tested combination
would have a nonnegative squared norm on every test, a contradiction.
This argument uses a real combination and needs no assumption that
the off-diagonal entries of the candidate table are already Hermitian.

## Replacement and boundary

For each genuine fused probe use the **separate** Hilbert space
$\mathcal K_{H_K}(V_i^\vee\otimes V_j)$ of P13.12. The comparison arrows
between these spaces are the intertwiners of the probes acting by
precomposition. They compose with adjoints and levels by P13.14 at
691c7a2. Positive joint Grams of maps arise from composition into
a common target and its Hilbert–Schmidt pairing. Identifying that
pairing with (2) is precisely the extra law excluded above. The
obstruction persists in the presence of exact RH and Artin holomorphy.

[d]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf
[ram]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/Frobenius.lean#L72-L79
