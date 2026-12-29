# Can prime returns construct the invariant projections before localization?

**P13.26–28 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An independent positive branch of P13.transfer@1 for P11. Uses only
the finite-product and permutation identities of P13.4 ⟨1⟩1–4 and
P13.10 ⟨1⟩1, at [427e27d](euler.md) and [0b985fa](growth.md).
For clarity the external ingredients actually needed are pinned below.
No zero location, Artin holomorphy, effective Chebotarev, equality
of prime densities in conjugacy classes, or target projection enters
the construction. The price is a simultaneous frame for the returns.

## Inputs and operations

Fix a finite Galois extension $L/K$ of number fields, $G=\operatorname{Gal}(L/K)$,
$D=|G|$. Discard the finitely many ramified places and optionally any
fixed further finite set. At each remaining finite place $v$, use just
one representative $g_v\in G$ of its arithmetic Frobenius conjugacy
class. The choices can be arbitrary and even vary across cutoffs.
Within one experiment all legs at $v$ must use the **same** representative
in the given common transport model. A simultaneous change of frames
on all operations is allowed. Only the return matrices on the probes
used, their adjoints, the place norms and common controlled choices
are used by the averaging rule. The group model is a hypothesis for
its proof.

For $0<\epsilon<1$ retain $Nv\le\exp(\epsilon^{-2})$ and set
$$
 b_v=\epsilon\frac{\log Nv}{(Nv)^{1+\epsilon}},
 \qquad B=\sum b_v,\qquad p_v=b_v/B .
 \tag{1}
$$
Work once $B>0$. For a unitary representation $R$ of $G$ define
$$
 M_\epsilon(R)=\tfrac12\,1+
  \tfrac14\sum_v p_v\bigl(R(g_v)+R(g_v)^*\bigr).
 \tag{2}
$$
All logarithms are natural. If finitely many omitted returns are
instead filled by arbitrary elements of $G$ with consistent frames,
the conclusions below are unchanged. The proof uses the estimates
only for the unramified part.

## External input boundary

At [S, pin and trust ledger 4ee6c4e](sources.md) use the following
internal declarations.

- [Artin/Basic 55–61, 128–140 and 167–199][a] gives equality of the
  right-half-plane Euler product of a transitive permutation probe
  on $G/H$ with the ideal series of $L^H$, by induction from $1_H$.
  Indeed the permutation representation is exactly the coset model
  induced from the trivial line. This part uses no continuation of
  nontrivial irreducible products.
- [Artin/Frobenius 72–79][r] confines nontrivial inertia to primes
  over the discriminant. Finiteness also follows for a chosen
  larger finite omission.
- [Dedekind/Zeros 34–77][z] gives holomorphic continuation of
  $(s-1)\zeta_F(s)$ with nonzero value at 1 for every number field
  $F$ used. Only a neighborhood of 1 is needed. The nonzero residue
  uses the class number formula. The continuation here comes from
  [Completed 120–141][c], independently of the zero-location result.

[a]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/Basic.lean#L55-L199
[r]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/Frobenius.lean#L72-L79
[z]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Dedekind/Zeros.lean#L34-L77
[c]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Dedekind/Completed.lean#L120-L141

## P13.26 · A uniform projection from arbitrarily chosen lifts

**Inputs.** The above finite extension, common lifts and (1)–(2).
No membership oracle for an intertwiner space is permitted in (2).

**Output.** $B=1+O_{L/K,S}(\epsilon)$, where $S$ denotes the
additional fixed omissions. For all sufficiently small $\epsilon$
and **simultaneously for all unitary representations**,
$$
 0\le M_\epsilon(R)\le1,\qquad
 \|M_\epsilon(R)^n-P_{R^G}\|
  \le (1-1/(8D^4))^n,\qquad n\ge1 . \tag{3}
$$
Here $P_{R^G}$ projects to the fixed vectors. The starting threshold
can depend on the extension and omissions. The exponent bound
does not depend on dimension or on the lift choices. Even one
choice per prime in the indicated finite set generates $G$. No
effective height for the threshold is claimed.

**⟨1⟩1.** For every finite $G$-set $Y$,
$$
\sum_v b_v\,\#Y^{g_v}=\#(G\backslash Y)+O_{L/K,S,Y}(\epsilon).
\tag{4}
$$

**Proof.** Decompose into orbits. For one orbit $G/H$ the full
permutation product equals $\zeta_{L^H}$ by [Basic][a]. Work first
with the infinite sum at $s=1+\epsilon$.

> **⟨2⟩1.** The negative logarithmic derivative of this product is
> $\epsilon^{-1}+O(1)$.
>
> **Proof.** By [Zeros][z] write it locally as the simple pole
> $1/(s-1)$ times a holomorphic unit, then differentiate the logarithm.
> This is a derivative assertion, not an inference from a real-axis
> residue limit alone.
>
> **⟨2⟩2.** Prime powers $j\ge2$ and the removed places contribute
> $O(1)$ before multiplication by $\epsilon$.
>
> **Proof.** Expand the log derivative by P13.4 ⟨1⟩4, justified on
> each $\Re s>1$ by absolute convergence. Bound the trace by $|Y|$.
> The power tail is at most
> $|Y|\sum_v(\log Nv)/[Nv(Nv-1)]$. There are at most
> $[K:\mathbb Q]$ places above each rational prime with norm $p^f$,
> $1\le f\le[K:\mathbb Q]$, by the Chinese remainder argument
> of P13.19 ⟨1⟩1. Thus this sum converges by comparison to
> $\sum_{n\ge2}\log n/n^2$. A fixed omitted or ramified place
> contributes a convergent geometric series even at 1.
>
> **⟨2⟩3.** The truncation loses $o(\epsilon)$ in the weighted sum.
>
> **Proof.** The number of primes of any given integral norm is at
> most $[K:\mathbb Q]$. For $X=\exp(\epsilon^{-2})$ the omitted tail
> is bounded by the first-term error and a constant times
> $\epsilon\int_X^\infty (\log u)u^{-1-\epsilon}du
> =(\log X+1/\epsilon)X^{-\epsilon}$ up to a fixed factor.
> The first-term error is $O(\epsilon(\log X)/X)$ by monotonicity.
>
> **⟨2⟩QED.** The first-power trace is the number of fixed points.
> Multiply by $\epsilon$ and add over orbits. For a singleton this
> proves the formula for $B$ and justifies normalization.

**⟨1⟩2.** For every proper subgroup $H<G$, at least $1/(2D)$ of
the mass $p_v$ lies on elements having **no conjugate in $H$**,
once $\epsilon$ is sufficiently small.

**Proof.** Set $d=[G:H]>1$, $Y=G/H$, $X_v=\#Y^{g_v}$. A fixed
coset is exactly a conjugate in $H$ in this test. By (4) and
normalization, $\mathbb E X=1+O(\epsilon)$. Apply (4) also to
ordered pairs of **distinct** points in $Y$. This set is nonempty,
so $\mathbb E X(X-1)\ge1-O(\epsilon)$. Since $0\le X\le d$ is
integer valued,
$$
  X(X-1)\le d\,(X-1)_+,\qquad
  \mathbb E(X-1)_+=\mathbb EX-1+\Pr(X=0).
$$
Hence $\Pr(X=0)\ge1/d-O(\epsilon)$. There are only finitely many
subgroups, so one threshold works for all. The statistic is invariant
under every choice of representatives.

**⟨1⟩3.** Let $\mu(g)=\sum_{v:g_v=g}p_v$ and
$S_*=\{g:\mu(g)\ge1/(4D^2)\}$. This set generates $G$ as a monoid.

**Proof.** The total mass of elements outside $S_*$ is less than
$1/(4D)$ unless the complement is empty, in which case it is zero.
A proper subgroup containing $S_*$ contradicts step 2. In a finite
group inverses are positive powers, giving the monoid assertion.

**⟨1⟩4.** Equation (3) holds.

**Proof.** The average of the self-adjoint parts in (2) is a contraction.
Hence the lazy average in (2) is a positive contraction fixing the
invariants. For a vector $x$ perpendicular to the invariants set
$E=\langle x,(1-M_\epsilon)x\rangle$. Then
$$
 E=\tfrac14\sum_g\mu(g)\|R(g)x-x\|^2.
$$
Every $g$ is a product of at most $D-1$ elements of $S_*$, since
a shortest path from the identity has no repeated vertex. By
telescoping and unitarity,
$\|R(g)x-x\|\le (D-1)\sqrt{16D^2 E}$.
The uniform mean over $G$ of the squared left side equals
$2\|x\|^2$, because the uniform representation average is the
orthogonal projection onto invariants. Thus $E\ge\|x\|^2/(8D^4)$
for $D>1$. For $D=1$ the complement is zero. Restrict (2) to this
reducing complement and take powers to obtain (3).

**⟨1⟩QED.** The argument uses only two permutation moments for
each proper subgroup. Fixed finite changes in the marked sample
change those moments by $O(\epsilon)$ and preserve the conclusion.
This also gives the limit along $\epsilon=1/n$ with $n$ powers,
without knowing the starting threshold.

## P13.27 · Operator reciprocity and comparison cost

**Inputs.** P13.26, finite unitary probes $V,W$ in a common frame,
tensor access, adjoints, coherent controlled returns and a finite
ancilla prepared with the probabilities in (2). The place list
and the ability to select a common lift are supplied. A local
modification model can be substituted only if its marked returns
are identified with these in a single frame, respecting products
and duals. No global parameter matching is deduced.

**Output.** From local returns alone the rule produces the orthogonal
projection of the Hilbert–Schmidt operator space onto
$\operatorname{Hom}_G(V,W)$, and the invariant projection on any
finite list of tensor legs. These are positive contractions. They
compute the endpoint pairing and all linked invariant coefficients
once the selected group words can be implemented. The same choice
of cutoff works in all the finite legs of a network. Specifically,
$$
 \dim\operatorname{Hom}_G(V,W)
 =\lim_{\epsilon\downarrow0}\sum_v p_v
     \overline{\chi_V(g_v)}\chi_W(g_v)
 =-\operatorname{ord}_{s=1}L_K(s,V^\vee\otimes W).
 \tag{5}
$$
For the two equalities in (5) use the additional **endpoint** input
specified below. The projection construction in (3) needs neither
equality of (5).

**⟨1⟩1.** Apply (2) to $R(g)A=W(g)A V(g)^*$ and to any tensor of
the probe representations.

**Proof.** The actions are unitary by cyclicity of finite-dimensional
trace and the tensor metric. The first fixed subspace is exactly the
intertwiner space. For several legs it is the joint invariant
space, since (2) uses the **same** lift on every leg of a return.
Apply (3). Taking orthogonal projections is canonical and independent
of lift choices in the limit. Refinement to a common finite cover
gives the same limit for inflated probes, since its quotient maps
onto the original group. This proves both orders of a refinement
square by the same fixed-space description.

**⟨1⟩2.** The construction has a coherent amplitude implementation
and a uniform error law.

**Proof.** Prepare an ancilla superposition with amplitudes the square
roots of the weights for identity, forward and reverse in (2).
Control the corresponding unitaries, unprepare, and project onto the
initial ancilla state. The resulting block is exactly (2) by matrix
multiplication. Use fresh ancillas for successive powers, keeping
the failure branches. For unit input $x$ the joint success probability
is $\|M_\epsilon^n x\|^2$, within $2(1-1/(8D^4))^n$ of
$\|P_{R^G}x\|^2$ by the norm bound. There is no positive universal
lower success probability. In a product of contractions replacing
several ideal projections by such blocks, telescope the product.
The operator error is at most the sum of their individual errors.
This applies to placements on tensor factors by tensoring identities.
A composition along two nested levels restricts and then averages
as in P13.14 ⟨1⟩1–4 at 691c7a2. In particular successive
orthogonal averages onto nested invariant spaces give the smaller
projection, and changes of frame at an intermediate wire cancel.

**⟨1⟩3.** Linked coefficients are recovered with their marked words
and all projected preparations and effects.

**Proof.** Every group element is realized by a word of length at
most $D-1$ in the available lifts by P13.26 ⟨1⟩3–4. A specified
word gives the product on that probe by the representation law.
For unit preparations and effects apply the joint invariant projection
before and after the independent words on separate legs. The
resulting amplitude is $v((\rho_1(w_1)\otimes\cdots\otimes
\rho_s(w_s))u)$ on the invariant input and effect. The previous
step controls the approximation. Two representatives of the same
word in the group act identically. Fusion of two legs applies
their common word to the tensor. This agrees with either association
of three legs by the tensor product law. Implementing a named
external element still needs a dictionary from it to a word.

**⟨1⟩4.** Formula (5) follows from the endpoint order for a genuine
representation.

**Proof.** With $Y=V^\vee\otimes W$, take the assertion that the
Euler product has order $-\dim Y^G$ at 1 and has a nonzero
holomorphic leading factor. It follows from S.T at 4ee6c4e via
P13.4 ⟨1⟩5, or separately from D §2.1 pp. 5–6 at the same pin,
which uses abelian factorization and Brauer induction for this
endpoint, independently of zero localization. Repeat P13.26
⟨1⟩1 with character $\chi_Y$ and this endpoint expansion.
All power traces are bounded by $\dim Y$. The normalized first
moment is $\dim Y^G+O_Y(\epsilon)$. Vectorization identifies
$Y^G$ with the intertwiner space. This proves (5). In particular
the pairing on a list of probes is the Gram of their vectors of
irreducible multiplicities, since irreducible intertwiners are scalar
or zero.

**⟨1⟩QED.** The pole pairing genuinely admits the joint Gram that
the strip-order prescription of P13.21 at 519e85e generally
forbids. The endpoint construction and the strip transfer use
different experiments. A supplied simultaneous identification of
local returns induces the identical circuit, with any additional
operator-norm errors summed as in step 2.

## P13.28 · Why a common lift is needed

**Inputs.** P13.26 and an irreducible probe $V$ of dimension greater
than one. Compare two copies by the operator action in P13.27.
Allow the second leg to change its lift independently within the
conjugacy class at each prime.

**Output.** There is an assignment with the same one-leg conjugacy
data at every place for which the comparison projects to zero
instead of the one-dimensional space of scalars. The failure survives
the large-cutoff limit.

**⟨1⟩1.** Start with a fixed lift at every prime and divide the
list into two colors, alternating within each given group element in
order of increasing norm. Each color has asymptotically half of the
mass of every subset of $G$, up to $O_G(\epsilon)$ absolute error.

**Proof.** Use any fixed order for ties. For each element the
alternating sum at each cutoff is bounded by the first weight times
a fixed constant, since $(\log x)x^{-1-\epsilon}$ is decreasing
for $x\ge3$ and there are only finitely many earlier terms. Multiplying
by $\epsilon$ and dividing by $B\to1$ gives $O(\epsilon)$.
Sum over the finite group.

**⟨1⟩2.** Each color alone contains generators of uniformly positive
individual mass for small $\epsilon$.

**Proof.** P13.26 ⟨1⟩2 and step 1 give mass at least $1/(8D)$
in each color outside every proper subgroup, for small $\epsilon$.
The heavy-element argument of P13.26 ⟨1⟩3 now works at threshold
$1/(16D^2)$ within each color, without renormalizing.

**⟨1⟩3.** Choose $h$ with $V(h)$ nonscalar. For the second copy
keep the first color unchanged and conjugate all second-color lifts
by $h$.

**Proof.** Such an $h$ exists since all scalars would preserve every
line. A map fixed by all first-color generators must be scalar.
One fixed by all second-color generators must lie in the line
$\mathbb C V(h)$ by undoing that common conjugation. These lines
meet only in zero. The squared displacements from the two sets of
heavy generators control the squared distance to each of the two
lines by the telescoping estimate of P13.26 ⟨1⟩4, now with the
threshold of step 2. The sum of the two squared distances has a
strictly positive minimum on the unit sphere by compactness, since
the lines are distinct. Hence the lazy average has a uniform gap
below one for sufficiently small $\epsilon$, so its powers tend to zero.

**⟨1⟩QED.** A synchronized comparison recovers the scalar line by
P13.27. Independent lifts preserve the individual conjugacy records
and destroy it. This obstruction cannot be repaired by collecting
more one-leg marginals.

## Limits and next comparison

The bounds give a finite circuit at each cutoff, followed by a
mathematical limit. They do not automatically locate the first good
cutoff from anonymous access. With a supplied group and the observed
lifts one may certify generation by finite multiplication. For a
compatible profinite return system, the same limit holds on each
finite-quotient subspace. If a sequence of common contractions acts
on a Hilbert completion with dense union of these subspaces, this
implies strong convergence there by approximation. A uniform gap
through all levels is not asserted.
