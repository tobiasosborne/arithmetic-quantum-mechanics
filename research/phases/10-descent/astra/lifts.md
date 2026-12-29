# Which scalar from projective changes is the algebra class?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Matrix input adapter for P10.descent@1. Arithmetic linear maps in this
note act on vector spaces over a splitting field. They need no norm
and have no assumed action on laboratory amplitudes.

## P10.5 · Semilinear lift adapter

**Inputs.** Any field $F$, a finite central simple algebra $A/F$ of
dimension $a^2$, finite Galois splitting field $L/F$ with group $G$
of order $n$ and a trivialization
$\varphi:\operatorname{End}_L(V)\to A\otimes_F L$, $V=L^a$.
Let $g$ act entrywise in the given coordinates. Set
$$
 \theta_g=\varphi^{-1}(1\otimes g)\varphi,\qquad
 \theta_g(X)=U_g\,g(X)\,U_g^{-1},\quad U_1=1.
$$
Choose implementing matrices by linear intertwining, without a scalar
normalization beyond the identity.

**Output.** The cochain for $[A]$ in the crossed-product convention is
$$
 c(g,h)=U_g^{-1}U_{gh}\,g(U_h^{-1})
       =\big(U_g\,g(U_h)\,U_{gh}^{-1}\big)^{-1}
       \quad\text{as a scalar in }L^\times .
$$
It is computable by matrix arithmetic from transition data and
well defined up to a coboundary and inflation. Tensoring multiplies
cochains on a common layer. Split factors do not affect the class.
The opposite algebra reverses it. Cochains for pullbacks to an
extension may be formed by the same construction on any new splitting
field, using restricted matrices where the splitting fields are
compared. Replacing the cochain by the uninverted scalar discrepancy
would compute the negative class.

**Dependencies.** [M3 and S1](sources.md). M3 supplies the crossed-product
classification, innerness and simplicity. S1 fixes the matrix
convention. This adapter does not infer a splitting from an unmarked
complex matrix register.

**⟨1⟩1.** For every $g$ the matrix $U_g$ exists and the space of
linear intertwiners is its $L$-span.

**Proof.** The composite of $\theta_g$ and inverse entrywise $g$ is
an $L$-algebra automorphism of the full matrix algebra. Apply M3
(Theorem 2.10) over $L$ to the identity and this automorphism. Any
other intertwiner, multiplied on the left by $U_g^{-1}$, commutes
with all matrix units and so is scalar. Solving the resulting linear
system and taking any nonzero solution suffices.

**⟨1⟩2.** Write $S_g=U_g g$ on $V$. Then
$S_g S_h=d(g,h)S_{gh}$ for a normalized scalar 2-cocycle $d$.

**Proof.** The equality $\theta_g\theta_h=\theta_{gh}$ follows by
cancelling $\varphi\varphi^{-1}$. Thus $U_g g(U_h)$ implements the
same automorphism as $U_{gh}$ after removing the entrywise action.
Use ⟨1⟩1 to obtain $d$. Comparing both associations of $S_g S_h S_k$
gives $d(g,h)d(gh,k)=g(d(h,k))d(g,hk)$ since the maps are
semilinear and invertible. $U_1=1$ gives normalization.

**⟨1⟩3.** The crossed product $B=L*_{d}G$ has class $-[A]$.

**Proof.** View $V$ over $F$ and $A$ as acting by
$\varphi^{-1}(A\otimes1)$.

> **⟨2⟩1.** Scalars from $L$ acting on $V$ and $e_g\mapsto S_g$
> define a unital representation of $B$ commuting with $A$.
>
> **Proof.** Semilinearity and ⟨1⟩2 give the two multiplication
> relations of M3. Conjugation by $S_g$ on $L$-linear endomorphisms
> is $\theta_g$, which fixes the given image of $A$.
>
> **⟨2⟩2.** $A\otimes_F B\to\operatorname{End}_F(V)$ is an
> isomorphism.
>
> **Proof.** The map from ⟨2⟩1 is unital. Its domain is simple by
> M3 (Lemma 3.13 and Corollary 2.8), so it is injective. The two
> dimensions are $a^2n^2$ and $(an)^2$.
>
> **⟨2⟩QED.** The target in ⟨2⟩2 is split, so the two classes
> sum to zero.

**⟨1⟩4.** $c=d^{-1}$ is the stated representative for $[A]$.

**Proof.** From ⟨1⟩2,
$U_{gh}=d(g,h)^{-1}U_g g(U_h)$, giving the first formula and
identifying it with S1. M3 (Theorem 3.14) carries multiplication of
cocycles to addition of classes. Apply ⟨1⟩3.

**⟨1⟩5.** The class respects changes of coordinates, products and
extension of scalars.

**Proof.** Check the generating choices.

> **⟨2⟩1.** Replacing $U_g$ by $\lambda_g U_g$ multiplies $c$ by
> $(\partial\lambda)^{-1}$. A change of trivialization by
> $\operatorname{Ad}(P)$ permits $U'_g=P^{-1}U_g g(P)$.
>
> **Proof.** Substitute in ⟨1⟩2. The $g(P)$ factors cancel with the
> adjacent inverses, and scalar conjugation by $P$ fixes $d$. Every
> trivialization change has this form by M3.
>
> **⟨2⟩2.** Tensoring the matrices on a common Galois layer multiplies
> $c$ entrywise, with the split trivialization giving $1$.
>
> **Proof.** Apply ⟨1⟩2 to the tensor product of the intertwiners.
> The opposite class is inverse since the algebra and its opposite
> act by left and right multiplication on the underlying algebra,
> giving the full endomorphism algebra by M3, Corollary 2.9.
>
> **⟨2⟩3.** Scalar change along $F\to F'$ with a selected embedding
> $L\to L'$ into a finite Galois splitting layer over $F'$ carries
> the lifted formula to its pullback along
> $\operatorname{Gal}(L'/F')\to G$.
>
> **Proof.** The image of $L$ is stable by normality. Extend
> $\varphi$ and the matrices to $L'$ using the embedding. The
> restricted matrices implement the action on the extended algebra
> by the same formula. The group restrictions and coefficient
> embeddings compose strictly. Any two presentations can be compared
> on a common finite Galois layer by ⟨2⟩1. Inflation agrees with
> this comparison by M3, Corollary 3.16.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–3. Identities act by the unchanged
> entries and the same tensor multiplication results in either
> association.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct and identify the cochain.
Step ⟨1⟩5 proves the asserted laws.

## Diagnostics and limits

A class of order two is an inadequate sign test. On an unramified
degree-three carry algebra of M3, ⟨1⟩3 assigns the raw discrepancy to
the inverse generator, distinguishable using the imaginary quadrature.
The split algebra tensor its opposite must give a trivial phase. No
metric or embedding $L^\times\to U(1)$ has been posited. For a
cohomological class supplied directly as a normalized 2-cocycle, this
matrix conversion is skipped and there is no second inversion.
