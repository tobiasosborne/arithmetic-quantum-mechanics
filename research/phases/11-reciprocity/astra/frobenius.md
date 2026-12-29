# Can closed points address an arbitrary marked loop?

## P11.16 · Bounded Frobenius powers v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A topology and precision clause of
`P11.reciprocity@1` for global function fields. **Depends** on the
paper statement EK below. For the arithmetic dictionary use P11.15
at `c9be96c`, [transport.md](transport.md) ⟨1⟩1 and ⟨1⟩5.
The proof uses powers and does not require equidistribution in a single
degree. This matters for covers with enlarged constants.

**Inputs.** Let $X/\mathbb F_q$ be smooth projective geometrically
connected of genus $g$, $U=X\setminus S$ for a finite set of closed
points, $\Gamma=\pi_1(U,\bar\eta)$, $\ell\nmid q$. Use the geometric
Frobenius class $F_x$ at each $x\in |U|$. Its inverse convention gives
the same statements with all powers inverted. Let $b_v\ge0$ be integers
for $v\in S$. A quotient or linear system has **bound $b$** if trivial
on the upper-numbering groups $I_v^u$ for all $u>b_v$. Use the same
arithmetic inertia markings in all comparisons. Define
\[
 D_b(R)=\sum_{v\in S}\max(1,R b_v)[v],\quad
 N_b(R)=4R^2\left\lceil
     \log_q\!\big(2R^2(2g+2\deg D_b(R)+1)\big)\right\rceil,\quad R\ge1.
\]
Write $P(L)=\{(x,t):x\in|U|,\ t\ge1,\ t\deg x\le L\}$.
These are finite sets since a finite type scheme has finitely many
points over a given finite field.

**Output.** The following bounds hold with the same $U,b$.

- Pure weight-zero continuous semisimple rank-$R$ representations over
  $\overline{\mathbb Q}_\ell$, defined over finite extensions and
  satisfying the bound, are determined by $\operatorname{tr}(F_x^t)$
  on $P(N_b(R))$.
- In any continuous finite quotient $Q$ of $\Gamma$ with $|Q|\le M$
  and bound $b$, every nonidentity element is conjugate to the image
  of $F_x^t$ for some $(x,t)\in P(MN_b(M^2))$.
- There are at most $M 2^{|P(N_b(M))|}$ distinct kernels of such
  quotients. The common quotient by their intersection has order
  $\le M^{M 2^{|P(N_b(M))|}}$ and the same bound $b$. It is a
  **finite resource**, with no assertion yet that its complete cover
  list is effectively supplied by a given raw law.

In particular $\{1\}$ and all conjugates of all positive Frobenius
powers are dense in $\Gamma$, and this suffices to approximate every
continuous conjugation-invariant word evaluation.

### Proof

**⟨1⟩1.** The first bullet follows from EK Proposition 5.2.

**Proof.** The upper filtration gives an increasing chain of invariant
spaces with total jump dimension at most $R$. By EK Definition 3.1
its positive breaks contribute at most $R b_v$ to Swan at $v$.
The effective divisor $D_b(R)$ bounds these and has exactly the
boundary as support, including tame punctures. Restriction from
$\Gamma$ to the Weil group preserves semisimplicity by density:
a subspace stabilizer is closed and the Weil subgroup contains the
geometric kernel and has dense degree image. The topology there is
finer, so the finite-extension continuity condition is preserved.
At an $\mathbb F_{q^a}$ point of underlying degree $e$ the Frobenius
trace is that at $F_x^{a/e}$. Thus the finite list in the statement
is exactly the trace comparison required by EK. An intertwiner on the
Weil subgroup intertwines on its profinite closure by continuity.

**⟨1⟩2.** Fix $1\ne h\in Q$ and $C=\langle h\rangle$ of order $m$.
There are equal-dimensional finite representations $V_+,V_-$ of $Q$
whose trace difference is positive precisely on the conjugates of
generators of $C$, and zero elsewhere.

**Proof.** Let $\mathcal P$ be the set of primes dividing $m$. For
$J\subseteq\mathcal P$ let $C_J$ be the subgroup of index
$\prod_{p\in J}p$ in $C$. Use the following signed sum, separating its
even and odd terms into $V_+$ and $V_-$:
\[
      \sum_{J\subseteq\mathcal P} (-1)^{|J|}\,|C_J|\, k[Q/C_J],
       \qquad k=\overline{\mathbb Q}_\ell .
\]

> **⟨2⟩1.** Both sides have rank $R=|Q|2^{|\mathcal P|-1}\le M^2$.
>
> **Proof.** Each term has rank $|Q|$. Half the subsets have each
> parity, and $2^{|\mathcal P|}\le m\le M$.
>
> **⟨2⟩2.** The trace difference at $u$ counts the $a\in Q$ with
> $a^{-1}ua$ a generator of $C$.
>
> **Proof.** Multiplication by $|C_J|$ turns the number of fixed cosets
> into the number of $a$ with $a^{-1}ua\in C_J$. The proper nongenerators
> of $C$ form the union of its prime-index subgroups. Apply
> inclusion-exclusion inside $C$.
>
> **⟨2⟩QED.** The count at $h$ is nonzero, and all counts have the
> stated support.

**⟨1⟩3.** A bounded Frobenius power realizes the class of $h$ in $Q$.

**Proof.** Pull the two modules of ⟨1⟩2 back to $\Gamma$. They are
semisimple by averaging over the finite group, defined over a finite
extension (permutation matrices), pure of weight zero by finite order
and have bound $b$. They are different by surjectivity and the trace
at $h$. By ⟨1⟩1 there is a distinguishing $(x,t)$ with
$t\deg x\le N_b(R)\le N_b(M^2)$. The image of $F_x^t$ is conjugate
to $h^c$ with $c$ invertible modulo $m$ by ⟨1⟩2. Raise to the positive
inverse exponent at most $m$. This proves the claimed bound.

**⟨1⟩4.** The number and size bounds on common quotients hold.

**Proof.** For a quotient of order $a\le M$ take its regular permutation
representation. It has trace $a$ on the kernel and zero elsewhere.
It satisfies ⟨1⟩1 by the same checks as in ⟨1⟩3. Thus its binary trace
pattern on $P(N_b(M))$ and its order determine the kernel. Count
patterns and orders. The quotient by the intersection embeds in the
finite product over distinct kernels. All specified high inertia groups
are killed in every factor and hence in the product.

**⟨1⟩5.** The density assertion holds.

**Proof.** For any finite quotient one can choose a finite $b$.
Indeed each image of the decreasing closed upper filtration is eventually
trivial: otherwise a common nonidentity image has nested nonempty
closed lift sets in a compact group, contradicting trivial intersection
of the filtration (EK §3.1). Take ceilings at the finitely many boundary
places. Apply ⟨1⟩3 to each quotient. The identity can be supplied by
the empty word. Any conjugator in a quotient lifts to $\Gamma$, so
the representatives meet every basic open of the quotient topology.
A continuous class function is determined by these values in a
Hausdorff codomain. For an explicit net at $w$, direct the open normal
subgroups by reverse inclusion and choose powers conjugate to $w$
modulo each, using the identity if appropriate. After conjugation the
net converges to $w$. Its class-function values are unchanged. Apply
this construction to each *ordered word*, not to separately unframed
approximations of its letters.

**⟨1⟩QED.** Steps ⟨1⟩1, ⟨1⟩2–3, ⟨1⟩4 and ⟨1⟩5 give the four
conclusions.

## Reference EK

H. Esnault and M. Kerz, [A finiteness theorem for Galois representations
of function fields over finite fields (after Deligne), v3](https://arxiv.org/pdf/1208.0128v3#page=17),
29 November 2012, local PDF read 2026-12-29. SHA-256
`7cfa577ce790183284f7699fadfeb30c23e0a9ebfc24ceca24c8d9bdc0894ea7`.
§2.1 p. 4 gives semisimple Weil classes with finite coefficient extent.
§3.1 pp. 7–8 and Definitions 3.1, 3.3, 3.4 pp. 8–9 give the filtration,
Swan convention and complexity. §4.1 pp. 11–12 fixes the traces.
Proposition 5.2 (5.2) p. 17 gives equality of two pure weight-zero
rank-$R$ classes with Swan bounded by $D$ on a smooth geometrically
connected curve from equality of trace functions on all extensions of
degrees at most $4R^2\lceil\log_q(2R^2 C_D)\rceil$. We use that specific
proposition as an external theorem. We do not apply the intermediate
linear independence lemma on p. 18 to arbitrary lists of twists.

## Diagnostics and limits

A Frobenius class in one fixed degree has prescribed action on constants.
Such a list cannot address arbitrary cosets. Raising a representative
power in ⟨1⟩3 avoids requiring a single degree or an asserted
equidistribution error. One must still select actual finite quotients,
compute the corresponding Frobenius permutations and share the marked
word under test. The bound is uniform in the indicated ranks and
ramification caps. It is not a complexity claim for listing covers.
