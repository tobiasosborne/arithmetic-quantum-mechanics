# What information does a ring device place on the wire?

**Proposed · P02.rings@1 · v1.** This note fixes the forward experiment.
There is one rule for an arbitrary finite commutative ring with unit,
including $1=0$. A setting and a ray are control handles without names for
the observer. The preparation device knows its fabrication parameters.
The observer has the tests of [P02.1](01-readout.md), with no arithmetic
oracle. Reversible transport, if used, is flat on projectors. All vector
spaces of states have counting inner product. Characters have values in
the complex unit circle.

## Definitions

Write $q=|R|$, $A=(R,+)$, $H_R=\ell^2(A^2)$ and $D=q^2$.
A primitive column $(r,s)^t$ has $ar+bs=1$ for some $a,b\in R$.
Its direction $L$ is the image of $t\mapsto(rt,st)$ in $R^2$.
Use the following readout on $H_R$ for each chosen direction,
\[
           q^{-1/2}\sum_{l\in L}\nu(l)|z+l\rangle,
        \qquad z\in A^2/L,\qquad \nu\in\widehat L.                 \tag{1}
\]
Here $z$ in a ket denotes any lift. Only the rays are retained.

The **full** signature uses every distinct direction. The **affine**
signature uses $\infty=(0,1)$ and the slopes $(1,a)$ for all $a\in R$.
The **generating** signature uses $\infty$ and a set of slopes containing
$0,1$ which generates $R$ as a unital ring. In that signature the set
itself is additional presentation data. For the zero ring each signature
uses the unique one-dimensional readout once. These variants have
different symmetry groups and costs.

An outcome is never indexed by a polynomial or a candidate homomorphism
on the operational side. A single tensor permutation protocol reads all
instances. The number of settings can grow. The full signature is the
one used for product compatibility unless expressly indicated.

## Results and proofs

### P02.3 · Direction and displacement laws

**Inputs.** Any $R$ and any signature above. On
$V=A\oplus\widehat A$ put
\[
 q_a(x,\chi)=\chi(ax),\qquad
 B_a((x,\chi),(y,\eta))=\chi(ay)\eta(ax),\qquad
 T_a(x,\chi)=(ax,\chi\circ L_a)
\]
where $L_a y=ay$. For $v,w\in V$ define
$X_v|t\rangle=|t+v\rangle$ and
$Z_w|t\rangle=B_1(w,t)|t\rangle$ on $\ell^2(V)$. A displacement
is the projective class of $X_v Z_w$. Here and below $r v$ abbreviates
$T_r v$.

**Output.** Formula (1) gives orthonormal bases. Two are mutually
unbiased exactly when the two columns form a basis of $R^2$.
After the unitary
\[
             F_R|x,y\rangle=q^{-1/2}\sum_{\chi\in\widehat A}
                              \chi(y)|x,\chi\rangle,               \tag{2}
\]
the vertical basis is coordinate and the slope $a$ basis comprises
$D^{-1/2} q_a k$ for $k\in\widehat V$.
The projective displacements form $W=V\oplus V$.
The direction $(r,s)$ is the complete joint eigenbasis of the subgroup
\[
                          D_{r,s}=\{(rv,sv):v\in V\}\subset W.      \tag{3}
\]
A displacement is diagonal in this basis exactly for labels in (3).
The full model respects direct products of rings by tensor product.
Isomorphisms act covariantly and unitarily on ring wires.

**Depends.** Local P02.2, steps ⟨1⟩1–5 in [01-readout.md](01-readout.md)
at 158b5199d13f2b9d76ef59a0fb526a656c99122b, applied to the finite
additive groups $A$, $A^2$, $L$, $V$ and their subgroups. No other input.

**⟨1⟩1.** A primitive column is injective as a map $R\to R^2$.
Two primitive columns have the same direction exactly for unit rescaling.

**Proof.** The row $(a,b)$ in the definition is a left inverse. If two
columns span the same image, express each as a scalar multiple of the
other and apply this left inverse to see that the scalars are inverse.
The converse follows by rescaling the parameter.

**⟨1⟩2.** Formula (1) is well defined and the stated transversality
criterion holds.

**Proof.** We check support and phases separately.

> **⟨2⟩1.** Each basis is orthonormal and independent of lifts as rays.
>
> **Proof.** Distinct cosets are disjoint. On a given coset use P02.2
> ⟨1⟩3. Changing the lift translates the character by a fixed element,
> multiplying the whole vector by a phase. There are $q^2$ vectors.
>
> **⟨2⟩2.** If the two columns form a basis, every pair of cosets meets
> in one point. Otherwise some two cosets are disjoint.
>
> **Proof.** The difference map from the two copies of $R$ onto the sum
> of the directions has domain size $q^2$. If onto $R^2$, it is
> bijective, and the column matrix has a linear inverse since the inverse
> of a bijective linear map is linear. Otherwise take a translate outside
> that sum. Multiplying one column by $-1$ does not change invertibility.
>
> **⟨2⟩QED.** The overlap modulus in the first case is $1/q$ by (1).
> A zero overlap in the second case rules out unbiasedness. The matrix
> condition is equivalently unit determinant by the two-by-two adjugate
> and multiplicativity of the determinant.

**⟨1⟩3.** Formula (2) gives the displayed forms for the vertical and
affine readouts.

**Proof.** P02.2 ⟨1⟩3 gives unitarity. A vertical coset has constant
$x$, and summing its character against $\chi$ leaves one dual coordinate.
For a line $y=ax+c$ the transformed coefficient at $(x,\chi)$ is
$q^{-1}\chi(ax)\chi(c)\xi(x)$ up to a common phase, where
$\xi\in\widehat A$. The last two factors run over $\widehat V$ by
P02.2 ⟨1⟩3,5.

**⟨1⟩4.** Polarizing $q_a$ by division gives $B_a$. The form $B_1$ is a
perfect symmetric bicharacter and the operators $T_a$ give a faithful
unital ring action on $V$ self-adjoint for $B_1$.

**Proof.** Expand $q_a(v+w)/(q_a(v)q_a(w))$. Nondegeneracy follows by
testing against $(y,1)$ and $(0,\eta)$ and using P02.2 ⟨1⟩2–3. One has
$B_a(v,w)=B_1(T_a v,w)=B_1(v,T_a w)$. Additivity uses pointwise
multiplication on the dual. Composition on that summand reverses order
but the multipliers commute. The unit acts identically and evaluation at
$(1,1_{\widehat A})$ distinguishes scalars.

**⟨1⟩5.** The displacement labels are faithful, with addition as
projective multiplication. Direction $(r,s)$ has precisely (3) as its
diagonal displacements.

**Proof.** Work in both pictures.

> **⟨2⟩1.** The projective composition rule is addition in $W$.
>
> **Proof.** Moving $Z_w$ past $X_{v'}$ contributes $B_1(w,v')$.
> A scalar displacement has zero shift and, by ⟨1⟩4, zero modulation.
>
> **⟨2⟩2.** Before (2), a translation by $l$ followed or preceded by a
> modulation by $\zeta\in\widehat {A^2}$ is diagonal on (1) exactly
> when $l\in L$ and $\zeta|_L=1$. The joint eigenspaces are the
> individual rays.
>
> **Proof.** Translation changes the coset unless $l\in L$, in which
> case it acts by the corresponding inverse character value.
> Modulation changes the character by $\zeta|_L$. Translations along $L$
> separate the characters and characters of $A^2/L$ separate the cosets
> by P02.2 ⟨1⟩2. This also shows that different directions have distinct
> readouts, by recovering $L$ from the diagonal translations.
>
> **⟨2⟩3.** The annihilator of $L$ consists of
> $(s\lambda,-r\lambda)$ with $\lambda\in\widehat A$.
>
> **Proof.** These pairs annihilate $L$ by commutativity. Their
> parametrization is injective by $ar+bs=1$, and the annihilator has
> order $q$ by P02.2 ⟨1⟩4 applied to the inclusion.
>
> **⟨2⟩4.** The image of these diagonal translations and modulations
> under (2) has labels (3).
>
> **Proof.** Translation by $(rt,st)$ shifts $x$ by $rt$ and multiplies
> by $\chi(st)$. Modulation by $(s\lambda,-r\lambda)$ shifts $\chi$
> by $r\lambda$ and multiplies by $\lambda(sx)$, up to a constant
> phase in a product. These are precisely $X_{rv} Z_{sv}$ for
> $v=(t,\lambda)$. Formula (2) interchanges the full translation and
> modulation coordinates on the second factor with the indicated sign.
> Thus all displacements are accounted for.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–4 give the assertion including diagonal
> necessity and uniqueness of the joint ray decomposition.

**⟨1⟩6.** The full experiment preserves products and every ring
isomorphism acts by a permutation unitary carrying the readouts.

**Proof.** A primitive column over $R\times S$ is exactly a pair of
primitive columns, and rescalings are independent by ⟨1⟩1. Cosets and
characters factor by P02.2 ⟨1⟩5 and the normalization is multiplicative.
Carry $(x,y)$ to $(f(x),f(y))$ under a ring isomorphism $f$.
Characters move by pullback along the inverse. These permutations
compose strictly, have adjoints given by the inverse, and agree with
the product identification by evaluating on pairs. Rebracketing and
swaps merely reindex the same tuples. The zero ring is the product unit.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give the stated measurement, action and laws.
For $q=1$ all groups are trivial and (1)–(3) give one ray as stipulated.

## Sources

The slope construction is suggested by [programme p. 18](../../../../proposal/programme/18.tex).
The full version and the displacement calculation were suggested by the
[finite algebra companion, “One construction” and “Symmetries”](../../../../proposal/experiments/finite_algebras/README.md),
revision 5af2b6838e3e881f43197efa3c01919f4f002a71. All assertions used
here were calculated above.

## Open scope

This forward calculation does not assume the observer can apply (2) or
the individual displacements. Inverting the readouts and implementing a
map are distinct obligations.

## Diagnostics

A nonunit determinant yields an actual forbidden transition between two
cosets by ⟨1⟩2. The full signature passes the test of performing two
isomorphisms on one factor while leaving the other alone by ⟨1⟩6.
For a product, a vertical direction on just one factor and a finite slope
on the other need not occur in the affine signature.
