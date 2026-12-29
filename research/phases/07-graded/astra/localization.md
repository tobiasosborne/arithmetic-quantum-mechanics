# Can one bound localize every twisted crossing at once?

P07.14 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1`, localization of the actual weighted update. We use an
external geometric trace theorem after constructing the open maps. The
ramification estimate below is uniform in the number of labels.

## Record

Let $Y,Z$ be the geometric base changes of proper finite type schemes over
$\mathbb F_q$, with marked opens $X\subset Y$ and $U\subset Z$ defined
over that field. Let $a,b:Z\to Y$ be pair maps defined over the same base
with $a^{-1}X=b^{-1}X=U$, $b$ finite. Both legs are proper since their
sources are proper and targets separated. Use an admissible weight $w$
for $b$ in the sense of P07.7, compatible at finite levels and invariant
under the power action. Allow a common $\ell$-power denominator after
rationalization. Write $V=C(X;Y)$ for the pointed complex, $k=\mathbb Q_\ell$,
$F=\pi^*$, $T=b_w a^*$ and $T_r=T F^r$ for $r\ge1$. The order of the
legs matters. The geometric first leg is twisted by $\pi^r$. All base
changes and gauge comparisons refer to the open maps of P07.7 and P07.11.

For a geometric closed point $z\in Z$ put $I_z=b^*\mathfrak m_{b z}
\cdot\mathcal O_{Z,z}$. Take any integer $d\ge1$ with
$\mathfrak m_z^d\subset I_z$ for every $z$. This includes the boundary
points. Put $Q_0=q^r$. For $n\ge1$, $\sigma\in S_n$, let
\[
 c_1=P_\sigma(\pi^r a)^{\times n},\qquad
 c_2=b^{\times n},\qquad
 W_{\sigma,r}=\operatorname{Eq}(c_1,c_2)\subset Z^n .
\]
Write $W_{\sigma,r}^\circ$ for its part in $U^n$.
The unsigned coordinate action is $P_\sigma$ of P07.13.
On the labelled geometric complex the operator $T_{\sigma,r}$ first
pulls by $c_1$, then uses the product weight along $c_2$. By pullback
variance this includes the inverse permutation in the left action.
Use $\operatorname{str}$ only on bounded finite-dimensional cohomology,
or the alternating trace of an indicated **finite free** model over a
finite ring. No trace of an infinite table map is taken.

## P07.14 · Uniform localization on products

**Inputs.** The above records with $Q_0>d$. For unit weights and identity
legs one may always take $d=1$, including for singular $Y$.
For general finite $b$ such a $d$ exists.

**Output.** For every $n$ and $\sigma$ the fixed scheme is finite.
Its local ideal at a fixed tuple $z=(z_j)$ equals the ideal of the
$c_2$-fibre at that tuple. The individual integrated geometric local
terms are
\[
   \lambda_{\sigma,r}(z)=
    \begin{cases}
       \prod_j w(z_j),& z\in U^n,\\
       0,&z\notin U^n .
    \end{cases}
\]
They give
\[
 \operatorname{str} H(T_{\sigma,r})
      =\sum_{z\in W_{\sigma,r}^\circ(K)} \lambda_{\sigma,r}(z),\qquad
 \operatorname{str}\big(S^n_{\rm gr}(H(T_r))\big)
      =\frac{1}{n!}\sum_{\sigma\in S_n}
          \sum_{z\in W_{\sigma,r}^\circ(K)} \lambda_{\sigma,r}(z).
\]
Here $K=\overline{\mathbb F}_q$ and $S^n_{\rm gr}$ uses the graded crossing.
For $b=1$ the fixed scheme is reduced, and the open part of its trace
**class** is canonically this vector of coefficients. In particular
one obtains one copy of the ground line for each twisted lift of
P07.13 with both legs equal to the identity and $w=1$.

**Dependencies.** P07.6–7 `a766a6a`, [incidence](site.md#p076--incidence-resolution)
⟨1⟩3–8 and [transfers](transfers.md#p077--weighted-transfer-and-composition)
⟨1⟩1–6. P07.9 `50c162b` [exterior map](tensor.md#p079--exterior-map-through-the-adic-limit)
⟨1⟩3–6. P07.11 `16d988e`
[simultaneous comparison](assembly.md#p0711--simultaneous-comparison-of-all-groupings)
⟨1⟩1–5. P07.13 `1c35efa` [labels](labels.md#record). E1–E4, E7 and V of
[sources](sources.md) at `847f0a0`, V2 at `1c35efa` and
[V3](sources.md#v3--the-contraction-criterion) in the accompanying source
log. In particular the localization of a trace is an external input.
We do not import a zeta identity or a divisor count.

**⟨1⟩1.** A bound $d$ exists independently of $n$.

**Proof.** Cover $Y$ by finitely many affines and bound the number of
module generators of the finite algebra of $b$ on them by one common
positive integer. This bounds the vector-space dimension of each
geometric fibre algebra and of every local factor. In an Artin local
algebra of dimension at most $d$ the powers of its maximal ideal drop
in dimension until zero. Equality at a stage implies vanishing there
by the following form of Nakayama's argument: for a finite generating
column of a module $M=\mathfrak m M$, the relation matrix has the form
$1-A$ with entries of $A$ in $\mathfrak m$ and hence unit determinant.
Thus the column vanishes. This proves the claimed bound in the local
fibre algebras. For the identity leg those algebras are fields.

**⟨1⟩2.** At every closed fixed tuple $z$ with common value $y$, put
$J=c_2^*\mathfrak m_y\cdot\mathcal O_{Z^n,z}$ and
$J'=c_1^*\mathfrak m_y\cdot\mathcal O_{Z^n,z}$. Then
\[
 J'\subset\mathfrak m_z J,\qquad
 (J')^N\subset J^{N+1},\qquad N=n(d-1)+1.
\]

**Proof.** Write $M_j$ for the extended maximal ideal from slot $z_j$
and $I_j$ for the extension of $I_{z_j}$ to the product local ring.

> **⟨2⟩1.** $J=\sum I_j$ and $J'\subset\sum M_j^{Q_0}$.
>
> **Proof.** At a $K$-point of the product the maximal ideal is generated
> by the coordinate maximal ideals, by taking the tensor of their
> residue maps to $K$. For the twisted leg, pulling a function vanishing
> at its target point through $\pi^r$ gives a $Q_0$th power of a function
> vanishing at the source point. On base-field affine charts take
> $Q_0$th roots of the scalar coefficients in the perfect field $K$.
> Pullback along $a$ preserves vanishing. The permutation just reorders
> the resulting containments.
>
> **⟨2⟩2.** The first inclusion in ⟨1⟩2 holds.
>
> **Proof.** $M_j^d\subset I_j$ and $Q_0\ge d+1$ give
> $M_j^{Q_0}\subset M_j I_j$. Apply ⟨2⟩1.
>
> **⟨2⟩3.** The second inclusion in ⟨1⟩2 holds.
>
> **Proof.** In an $N$-fold product of the summands in ⟨2⟩1 let $t_j$
> count the selections of slot $j$. Its contribution lies in
> $\prod I_j^{\lfloor Q_0t_j/d\rfloor}$. Each exponent is at least
> $t_j+\lfloor t_j/d\rfloor$. Some $t_j\ge d$ since $N>n(d-1)$,
> hence the sum of exponents is at least $N+1$.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 prove the two inclusions. Only the auxiliary
> contraction exponent $N$ grows with $n$. The threshold on $q^r$
> belongs to the single-slot map.

**⟨1⟩3.** The fixed ideal at $z$ equals $J$, and $W_{\sigma,r}$ is finite.

**Proof.** On an affine neighbourhood of $y$ the diagonal ideal is
generated by differences of the two copies of each function. Subtract
the common value at $y$ so both copies are taken from its maximal ideal.
Hence the fixed ideal $L$ is contained in $J$ and $J=L+\mathfrak m_z J$
by ⟨1⟩2. Apply the finite-module argument of ⟨1⟩1 to $J/L$. The local
ring of the fixed scheme is now that of a finite fibre, so each closed
point is isolated. More explicitly, on a finite type affine patch a
closed point with zero-dimensional local ring is a minimal as well as a
maximal prime. Each irreducible component has a closed point, which
therefore must be the whole component. Noetherianity gives finitely many
components. The resulting finite disjoint union of local Artin schemes
is finite over $K$. For $b=1$ its local rings are $K$.

**⟨1⟩4.** The external comparison V3 applies at every fixed tuple.

**Proof.** For a fixed $y$ remove from $Z^n$ the points of the finite
fibre of $c_2$ over $y$ where $c_1$ is different from $y$. This is an
open neighbourhood of the **whole** fixed scheme. On it the two ideal
inclusions of V3 for the closed point $y$ hold. At the points of the
remaining fibre this is ⟨1⟩2, and away from the fibre the second-leg
ideal is the unit ideal. The exponent works for all remaining points.
Thus the correspondence contracts near $y$ in a neighbourhood of its
fixed points. Each local component over $y$ is open, connected and
proper by ⟨1⟩3.

**⟨1⟩5.** Over $\Lambda_m$ each integrated term is the given stalk scalar
and the trace of the corresponding perfect complex is their sum.

**Proof.** Match all the geometric inputs before passing to the adic
field.

> **⟨2⟩1.** The data give the required cohomological correspondence
> $u:c_{2!}c_1^* A\to A$ for $A=j_!\underline{\Lambda_m}$ on $Y^n$,
> with $j:X^n\hookrightarrow Y^n$.
>
> **Proof.** The schemes are separated finite type over the algebraically
> closed field $K$, and $\Lambda_m$ is finite of $\ell$-power exponent
> with $\ell\ne p$. The sheaf is constructible, flat by its zero or
> free rank-one stalks, and concentrated in degree zero. Both inverse
> images of the open agree with $U^n$. Finite $c_2$ has no higher
> direct image by E2 and is proper, so E4 identifies its lower shriek
> with ordinary pushforward. Take the sheaf weight map of P07.7 and
> P07.9 ⟨1⟩3. By V §1.1.7 its action is exactly the first pullback
> followed by this map. The rebracketing in P07.7 ⟨1⟩2 is an
> identification of resolutions extending the identity on the pushed
> sheaf. It therefore realizes this same action on the sections of
> P07.6.
>
> **⟨2⟩2.** The term at $z$ is the product of the weights modulo
> $\ell^m$ on the open and zero elsewhere.
>
> **Proof.** By ⟨1⟩4 and V3, Theorem 2.1.3(b), the term equals its
> restriction to the closed point $y$. Since $c_2$ is finite, V §1.5.7
> takes the trace of the map on the summand indexed by this single
> geometric lift. It is the coefficient of ⟨2⟩1 on a line or is the
> map on a zero stalk. There is no extra scheme length inserted at
> this step. If length was the chosen weight it has already been used.
>
> **⟨2⟩3.** The finite-level trace is the sum of those terms.
>
> **Proof.** The ambient $Z^n$ and $Y^n$ are proper. Apply V2,
> Corollary 1.2.6. For the perfect complex on the point its ordinary
> categorical trace is the alternating trace on a finite free cochain
> model, using V2 §1.2.3. Indeed the coevaluation inserts each free
> basis vector and its dual, and moving the dual past its matching
> degree-$i$ vector for evaluation contributes $(-1)^{i^2}=(-1)^i$.
> Contracting the remaining entries gives the ordinary diagonal sum
> in that degree.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give the scalar comparison at every finite
> level. For identity second leg the reduced fixed scheme of ⟨1⟩3
> is a disjoint union of points, each with a ground line by V2
> equations (1.2)–(1.4) and §1.2.3. In these coordinates integration
> on a point is the identity. Thus ⟨2⟩2 gives the actual class too.

**⟨1⟩6.** The formula lifts to the rational cohomological supertrace.

**Proof.** Clear a common power of $\ell$ in the weight first. Choose once
the decomposition of the integral complex of the **product** in P07.9
⟨1⟩5. Compress its cochain endomorphism by inclusion and projection onto
the finite free summand. In every finite reduction these maps are still
homotopy inverses, and the compressed operator represents the same
derived map in ⟨1⟩5. The alternating trace of its integral matrices
therefore agrees with the finite sum of integral local terms modulo
every $\ell^m$. Both give the same element of $\mathbb Z_\ell$ by
separatedness. For $b=1$ this also applies to the compatible coordinates
of the local class individually. Invert $\ell$ and return the cleared
denominator, with the $n$th power of that scalar since every slot used
it once. Over the field, filter each degree by boundaries inside cycles
inside the full space. The endomorphism preserves this filtration. Its
trace is the sum on the three subquotients in a basis adapted to the
flag. The outer two cancel in adjacent degrees by the induced isomorphism
via $Q$. This leaves the supertrace on cohomology, proving the first
formula.

**⟨1⟩7.** Averaging gives the second formula.

**Proof.** P07.11 ⟨1⟩1–5 identifies the geometric labelled action with
the pullback permutation $P_{\sigma^{-1}}$ acting by the graded crossing
on $H(V)^{\otimes n}$, followed by the identical slot operator $H(T_r)$
in each factor. The placement follows from $c_1=P_\sigma(\pi^r a)^{\times n}$
and contravariance. The average over $\sigma$ is the subgroup projector
times that slot operator and is zero on its complementary kernel. By
P07.11 ⟨1⟩3 its image comparison is the symmetric word operation.
Take the finite-dimensional supertrace and apply ⟨1⟩6. For identity
legs the open tuples are precisely the lifts indexed by $\sigma$ of
P07.13. Their periodic coordinates lie in $K$ by P07.13 ⟨1⟩1.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–4 give the uniform geometric test and local scheme
description. Steps ⟨1⟩5–7 give the separate local terms, their trace
class for identity second leg and both weighted trace laws.

## Failure and scope

* Equality at the threshold cannot give a universal finite fixed set.
  On the projective line take $a=1$, $b=\pi^r$, $n=1$. Then $c_1=c_2$
  everywhere. At a geometric point a local parameter pulls back to
  the $q^r$th power of a parameter, so the least $d$ is exactly $q^r$.
  The fixed scheme is the whole line. Other correspondences below the
  threshold can still localize by different tests.
* A power of a finite-field correspondence or a composite of two spans
  uses the actual fibre product and weights of P07.7. Its bound belongs
  to its outgoing finite leg. The test $q^r>d$ applies uniformly in
  the **number of tensor slots**, not automatically to every iterate
  of an arbitrary outgoing map.
* The equality uses V2–V3. It does not derive localization from positivity
  or a Hilbert trace of the original table complex. The finite-level trace
  in ⟨1⟩5 is a perfect-complex trace. No trace is taken on arbitrary
  finite torsion cohomology modules.
