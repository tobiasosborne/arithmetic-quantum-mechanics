# Does the physical quotient recover Jacobian maps with the correct dagger?

## P08.14 · Covariant comparison and determinant degree · v1 · Proposed

Astra, 2026-12-29. A comparison **after** the construction in P08.10.
It does not use a Tate isogeny theorem.

**Inputs.** All spans of P08.7 for smooth projective geometrically
connected curves $C,D$ over $k=\mathbb F_q$, or their union over
finite extensions. Denote by $\mathcal A_k(C,D)$ the complex-linear
span over the indicated field of definition, modulo physical nulls.
The coefficient field of the Hilbert spaces remains $\mathbb C$.
For the comparison only take the Jacobians $J_C,J_D$ with canonical
principal polarizations $\lambda_C,\lambda_D$.

**Output.** A covariant complex-linear isomorphism on arrows
\[
  \Phi_{C,D}:\mathcal A_k(C,D)\ \longrightarrow\
             \operatorname{Hom}_k(J_C,J_D)\otimes_{\mathbb Z}\mathbb C .
\]
It preserves identities, composition and all scalar extensions, including
the geometric union. On integral geometric arrows it is already an
isomorphism of additive groups modulo the physical null relation.
It sends the graph update to the relative $q$-power Frobenius
$\pi_{J_C}$. On integral geometric labels the reversed arrow is
$\lambda_C^{-1}\Phi(X)^\vee\lambda_D$, extended conjugate-linearly
on complex coefficients. For any integral endomorphism label $X$ on
a positive-genus curve,
\[
 \det K(X)=\deg \Phi(X)
\]
where degree is zero for a nondominant homomorphism. In particular
$\det K(F_C)=q^{g_C}$. The determinant for the zero cut is one.
The claims compare the maps and degree law. There is no input of
a Tate module or a list of roots.

**Dependencies.** Local P08.7 at `212982a`
[span lengths](spans.md#proof), P08.8 at `9ed3720`
[gluing](gluing.md#proof), P08.9 at `9aed68a`
[coefficient extraction](integrality.md#proof), P08.10 at
`cf1610d` [operators](indexed.md#proof) and P08.13 at
`795985a` [Boolean kernel](kernel.md#proof).
External [V3–5](sources.md#coherent-geometry),
[J1–2 and A1](sources.md#integer-trace-without-cohomological-eigenvalues)
and [J3–4, A2](sources.md#jacobian-comparison-after-construction).
Source T is **not** an input here.

### Proof

**⟨1⟩1.** A normalized line $R$ on $C\times D$ defines a geometric
homomorphism $\alpha_R:J_C\to J_D$ given by
\[
   [x-x']\longmapsto
      [R|_{\{x\}\times D}\otimes R|_{\{x'\}\times D}^{\vee}].
\]

**Proof.** Work over the algebraic closure, choosing points $P,Q$ on
$C,D$. If either curve has genus zero its identity is null by P08.8
⟨1⟩5–6 and its Jacobian has dimension zero by J1, so both arrow
groups vanish. By P08.13 in this case every normalized line from a
span is trivial. Below assume both genera are positive.

> **⟨2⟩1.** Apply J1 to $D$ with point $Q$ and parameter $(C,P)$,
> using the factor exchange. This gives a pointed $b:C\to J_D$.
>
> **Proof.** Both axis restrictions are trivial by the normalization
> of P08.3. By J1, $b(x)$ is the degree-zero line class of this fibre.
>
> **⟨2⟩2.** There is a unique homomorphism $\alpha_R$ with
> $b=\alpha_R f_C$, $f_C(x)=[x-P]$.
>
> **Proof.** Apply J3 to the pointed map of ⟨2⟩1. Differences give
> the displayed formula. They generate $J_C(\bar k)$ since degree-zero
> divisors are sums of differences and represent all its line classes.
> Equality on those points is equality of morphisms from the reduced
> variety to the separated target.
>
> **⟨2⟩QED.** The formula is independent of the two anchor choices
> since pullbacks from $D$ cancel and those from $C$ restrict to
> constant lines. It also proves additivity under tensor product.
> Conversely every $\alpha$ is obtained by pulling the universal
> line for $D$ back along $1_D\times\alpha f_C$ and reversing the
> factors. The two constructions are inverse on normalized line
> classes by J1.

**⟨1⟩2.** Geometric integral span arrows modulo nulls identify exactly
with these homomorphisms.

**Proof.** On span words take $R$ to be the normalized tensor of the
lines of P08.7. By ⟨1⟩1 the zero homomorphism corresponds precisely
to the trivial normalized line, which is exactly a physical null
by P08.13 ⟨1⟩5. For surjectivity apply P08.7 ⟨1⟩5 to the inverse
line in ⟨1⟩1. The generating combination there is integral, using
component multiplicities with signs. Its difference from the given
line is null. By P08.13 the normalized difference is trivial.

**⟨1⟩3.** $\Phi$ preserves composition and units.

**Proof.** Denote the two legs of a span $X$ by $l_X,r_X$.

> **⟨2⟩1.** On degree-zero point divisors the formula in ⟨1⟩1
> sends a difference to the corresponding difference of
> $(r_X)_*[l_X^{-1}(x)]_0$.
>
> **Proof.** Before normalization the restriction to $\{x\}\times D$
> is the line of precisely that divisor. The presentation minors of
> P08.7 ⟨1⟩2 / ⟨2⟩1 commute with passage to this fibre. The resulting
> module is the finite pushforward from the scheme fibre by tensoring
> its finite presentation. Over the local discrete valuation rings of
> $D$ the determinant multiplicities are the module lengths by the
> elimination in P08.7 ⟨1⟩3. This yields the stated cycle. The
> horizontal and vertical normalizations cancel on differences.
>
> **⟨2⟩2.** For $Y:D\to E$ the fibre rule for $Y X$ is the
> composite fibre rule.
>
> **Proof.** The finite scheme over $x$ is
> $l_X^{-1}(x)\times_D Y$. Filter the finite-length module on $D$
> from ⟨2⟩1 by its residue fields at points $y$. Tensoring with
> the algebra of $Y$ over $D$ is exact by flatness of $l_Y$.
> Each resulting quotient is the fibre module for $l_Y^{-1}(y)$.
> Finite pushforward along $r_Y$ is restriction of scalars on
> charts and preserves exactness. Thus the lengths on $E$ add with
> exactly the multiplicities of the two successive rules.
>
> **⟨2⟩QED.** The diagonal gives $x\mapsto x$. Apply ⟨2⟩1–2 to
> differences and use generation from ⟨1⟩1 / ⟨2⟩2. Extend by
> linearity, with nulls already handled in ⟨1⟩2.

**⟨1⟩4.** The graph of $F_C$ maps to $\pi_{J_C}$, and the construction
commutes with coefficient conjugation.

**Proof.** On geometric point differences the graph gives
$[x-x']\mapsto[\sigma x-\sigma x']$ by ⟨1⟩3, since its source
leg is the identity. By J1 and J3 this is the Galois action on
$J_C(\bar k)$, hence precisely the relative $q$-power morphism on
points. Again use reducedness and separatedness. Conjugating any
span conjugates its fibre cycles by the length description, which
proves equivariance for all arrows and changes of curve equations.

**⟨1⟩5.** The isomorphism over every specified finite field holds
after rationalization, and then after complexification.

**Proof.** Use ⟨1⟩2 over the geometric field.

> **⟨2⟩1.** An arrow defined over the stage maps to a homomorphism
> over that stage.
>
> **Proof.** Its homomorphism is fixed by the Galois action in
> ⟨1⟩4. All defining data are finite over a common extension.
> Apply J3 descent with parameter $J_C$ and target $J_D$,
> enlarging the extension so the curve $D$ has a point.
> The homomorphism law descends since the two candidate maps
> agree after the same field extension.
>
> **⟨2⟩2.** Every homomorphism over the stage has a rational span
> preimage there.
>
> **Proof.** Choose a geometric preimage by ⟨1⟩2 defined over
> a finite extension. Compose both legs with base projections
> to the original curves, regarding that span over the smaller
> field. After extending back to the geometric field the result
> is the sum of all conjugates, since the finite field extension
> is separable. Its image is the extension degree times the
> given homomorphism by ⟨1⟩4. Divide by that degree.
>
> **⟨2⟩3.** No new linear relations are created on complexification.
>
> **Proof.** Rational relations can be cleared of denominators, and
> the integral quotient of ⟨1⟩2 is torsion-free since it is a
> subgroup of the additive Hilbert space. For any finite list of
> raw spans its Gram matrix has rational entries by P08.3 ⟨1⟩5–6.
> Its complex kernel is spanned by rational kernel vectors by
> row reduction. By positivity these are exactly the relations.
>
> **⟨2⟩QED.** Use ⟨2⟩1–3. Every extension square commutes on
> fibres by ⟨1⟩3, or by minors and flat pullback in P08.7.
> Successive extensions identify the same geometric homomorphism.
> This proves the claimed isomorphism, without integral descent
> being asserted for an unpointed ground field.

**⟨1⟩6.** The adjoint agrees with the polarized dual.

**Proof.** Write $N_C,N_D$ for the symmetric normalized addition
lines of J2 on the respective Jacobian squares. Throughout, products
of morphisms in a pullback specify their separate variables.

> **⟨2⟩1.** For $\alpha=\Phi(X)$ the normalized representative
> is $N_D(\alpha f_C(x),f_D(y))^\vee$.
>
> **Proof.** J2 and the inverse rule of ⟨1⟩1 give
> $N_D(f_D(y),-\alpha f_C(x))$. Use symmetry and the addition
> law of P08.9 ⟨1⟩2 / ⟨2⟩3.
>
> **⟨2⟩2.** Put $\beta=\lambda_C^{-1}\alpha^\vee\lambda_D$.
> Then $N_D(\alpha u,v)=N_C(u,\beta v)$ as line classes.
>
> **Proof.** J4 identifies the left side with the Poincaré line of
> $J_D$ pulled back by $(\alpha,\lambda_D)$. By A2 this is the
> pullback of the Poincaré line of $J_C$ by $(1,\alpha^\vee\lambda_D)$.
> Use J4 again, with $\lambda_C\beta=\alpha^\vee\lambda_D$.
>
> **⟨2⟩QED.** Transpose the representative in ⟨2⟩1, use ⟨2⟩2
> and symmetry of $N_C$, and recover the representative for $\beta$.
> Extend conjugate-linearly as in P08.8. This compares a previously
> proved dagger with the polarized dual.

**⟨1⟩7.** For $C=D$ of positive genus and integral $X$,
$\det K(X)=\deg\alpha$.

**Proof.** Put $d=2g_C$, $J=J_C$. Use the weighted intersection of
P08.9 with $n=d$, not its vanishing range.

> **⟨2⟩1.** For every integer weight list, the top intersection
> with label $X$ is $\deg\alpha$ times the same number for $1_C$.
>
> **Proof.** By ⟨1⟩6 / ⟨2⟩1 use the line $N_C^\vee$ on
> $J\times J$ and the map
> \[
>  C^d\longrightarrow J\times J,\quad
>   (x_i)\longmapsto
>   \left(\alpha\sum_i[u_i]f_C(x_i),\sum_j[v_j]f_C(x_j)\right).
> \]
> It is the identity-label map followed by $\alpha\times1$.
> If the first map drops dimension both numbers vanish by V3.
> Otherwise apply V3 to both maps. A nondominant $\alpha$ gives
> zero. For a dominant $\alpha$ the product map has degree
> $\deg\alpha$ by finite flatness in A2 and base change.
>
> **⟨2⟩2.** The coefficient at $\prod_i u_i\prod_j v_j$ of this
> intersection is $(d!)^2[T^d]D_X(T)$.
>
> **Proof.** P08.9 ⟨1⟩3 / ⟨2⟩1 and ⟨2⟩3 and ⟨1⟩4 / ⟨2⟩1–2
> apply without any dimension-drop hypothesis. The first factorial
> orders the chosen pairs, and the second comes from the permutation
> cycle sum.
>
> **⟨2⟩3.** $[T^d]D_X(T)=\det K(X)$.
>
> **Proof.** Triangularize the finite complex matrix $K(X)$ by
> taking an eigenvector and inducting on the quotient. Its power
> traces are sums of powers of the diagonal entries, even if it is
> not diagonalizable. P08.10 ⟨1⟩4 / ⟨2⟩3 and the formal logarithm
> give $D_X(T)=\det(1-TK(X))$. The sign at degree $d$ is positive
> because $d$ is even.
>
> **⟨2⟩QED.** Apply ⟨2⟩1–3 to $X$ and the identity, whose
> determinant is one. For the Frobenius use ⟨1⟩4 and V5 on
> the smooth $g_C$-dimensional Jacobian.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give an inverse, its exact kernel, the arrow
laws and naturality. Steps ⟨1⟩6–7 give the polarized dagger and
degree law. No prescribed spectrum or external positivity was used.

### Diagnostics and boundary

An arbitrary nonsurjective integral Jacobian endomorphism gives zero
top coefficient by ⟨1⟩7, even when some cyclic traces survive.
For Frobenius followed by its transpose, ⟨1⟩3 and ⟨1⟩6 transport
P08.8 ⟨1⟩7 to multiplication by $q$. Its degree is $q^{2g_C}$
by A2, agreeing with the product of the two determinants.
Fullness onto **all linear Frobenius intertwiners** has not yet been
used or proved here.
