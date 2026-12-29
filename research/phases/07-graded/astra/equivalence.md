# Which comparison survives a commuting update?

P07.4 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.graded@1`, uniqueness and maps after inverting quasi-isomorphisms.
The obstruction to strictly equivariant representatives in P07.3 is
retained. This note gives a different, explicitly stated equivalence.

## Record

Let $k$ be a field. Work in the category of algebraic cochain complexes
of $k$-spaces with one distinguished degree-zero cochain endomorphism.
Allow integer degrees and direct-sum totalization for intermediate
complexes. Charges if present are preserved. No analytic completion,
invertibility, semisimplicity, positivity or dagger is required. Strict
arrows are equivariant cochain maps. A quasi-isomorphism induces an
isomorphism on cohomology. The **localization** is the category obtained by
formally making all strict quasi-isomorphisms invertible. This deliberately
forgets chosen acyclic records.

For $(C,F),(D,G)$ use the graded space $L^j$ of all degree-$j$ linear maps
$C\to D$ preserving charges. Put
\[
 \delta a=d_D a-(-1)^j a d_C,\qquad T a=G a-a F.
\]
Write $L_H^j$ for the graded maps of degree $j$ between the cohomology
spaces and $T_H$ for the same difference with the induced updates.

## P07.4 · Comparing objects and all their maps

**Inputs.** The above category. For the graded symmetric construction
take characteristic zero, positive primitive charges and the cut laws of
P07.2 (`c71795d`, [definitions](cuts.md#definitions-and-record)).
For that application also allow integer cochain degrees in roofs. The
formulas of P07.2 use only parity of those degrees and nonnegativity of
**charge**.

**Output.** The localized Hom is the following quotient of explicit pairs
\[
 \frac{\{(a,b)\in L^0\oplus L^{-1}:\ \delta a=0,\ Ta=\delta b\}}
 {\{(\delta r,Tr-\delta z):\ r\in L^{-1},\ z\in L^{-2}\}} .
\]
It fits into a natural exact sequence
\[
 0\longrightarrow\operatorname{coker}(T_H:L_H^{-1}\to L_H^{-1})
 \longrightarrow\operatorname{Hom}_{\rm loc}((C,F),(D,G))
 \longrightarrow\ker(T_H:L_H^0\to L_H^0)\longrightarrow0.
\]
The left terms form a square-zero ideal. Objects are classified up to
localized isomorphism by the full graded cohomology with update. Every
intertwiner lifts and its possible lifts form a torsor under the left
term. Tensor products, graded symmetric powers in characteristic zero and
extensions of the update descend to this comparison. With all cuts and
merges retained, localizing cut laws at quasi-isomorphisms reduces to
this same classification on their primitives.

**Dependencies.** For the tensor and cut applications only, P07.2
`c71795d` ⟨1⟩4–8 and P07.3 `18ea20d`
[all-charge contraction](contraction.md#p073--all-charge-contraction)
⟨1⟩3–5. Their scalar and sign hypotheses are the indicated ones.
The underlying splitting of a complex of vector spaces used below is
also given directly in P07.3 ⟨1⟩2 and works over every field, degree by
degree without boundedness.

**⟨1⟩1.** The displayed quotient is the Hom of a category $\mathcal W$
with strict arrows mapped to $(a,0)$.

**Proof.** In degree $j$ use pairs $(a,b)\in L^j\oplus L^{j-1}$ with
differential $\partial(a,b)=(\delta a,T a-\delta b)$. For a composable
pair $(c,e)$ of degree $i$ define
\[
 (c,e)(a,b)=(ca,e a+(-1)^i c b).
\]
Here and below $T$ uses the updates at the source and target of its
argument. The identities $\delta^2=0$, $T\delta=\delta T$ give
$\partial^2=0$. Expanding a triple product with outer pair $(u,v)$ of
degree $h$ gives the same second entry
$vca+(-1)^h uea+(-1)^{h+i}u c b$ in both orders. Expanding the second
entry of the product differential gives
\[
 (T c-\delta e)a+c(Ta-\delta b)+(-1)^i e\delta a
       +(-1)^{i+1}(\delta c)b .
\]
This is the signed product rule. Thus the product descends to degree-zero
cohomology, with identity $(1,0)$. Strict arrows give cycles there.

**⟨1⟩2.** Cohomology of $(L,\delta)$ identifies with $L_H$ by action on
cycles, compatibly with $T$.

**Proof.** Choose decompositions into boundaries, representatives and
lifts of boundaries by extending bases as in P07.3 ⟨1⟩2. Denote the
representative inclusion by $i_C$, projection by $p_C$ and inverse on
boundaries by $h_C$, and likewise for $D$. They satisfy
$d h+h d=1-i p$. Any graded map $w$ of the cohomologies has a closed
lift $i_D w p_C$. For a closed map $u$ of degree $j$ one has
\[
 u-i_Dp_D u i_Cp_C
 =\delta\big(h_Du+(-1)^j i_Dp_D u h_C\big).
\]
This follows by the signed product rule and $\delta u=0$. Boundaries act
trivially on cohomology, so this proves bijectivity. The induced map
commutes with left and right composition by cochain maps, including
$G,F$, without equivariance of any decomposition.

**⟨1⟩3.** $\mathcal W$ has the asserted exact sequence and square-zero
ideal.

**Proof.** Send $(a,b)$ to $H(a)$.

> **⟨2⟩1.** The image equals $\ker T_H$ in degree zero.
>
> **Proof.** The cycle equation $Ta=\delta b$ proves containment.
> Conversely lift a graded intertwiner first by ⟨1⟩2. Then $Ta$ has
> trivial class, so is $\delta b$ by the same step.
>
> **⟨2⟩2.** The kernel is the stated cokernel.
>
> **Proof.** When $H(a)=0$, write $a=\delta r$ by ⟨1⟩2 and subtract
> $\partial(r,0)$. This leaves $(0,b-Tr)$ with closed second entry.
> Two such representatives differ by a boundary exactly when the
> difference of the second entries is $Tr'-\delta z$ with $\delta r'=0$.
> Apply ⟨1⟩2 in degree $-1$.
>
> **⟨2⟩3.** Composition on this kernel uses only the ordinary graded maps
> on the two sides, and two kernel maps compose to zero.
>
> **Proof.** Use $(0,b)$ for a kernel class and multiply by the formula
> of ⟨1⟩1. Only the first entry of the other map contributes. Step
> ⟨1⟩2 identifies the result with pre- or postcomposition on $L_H$.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 prove exactness, naturality and the ideal law.

**⟨1⟩4.** A morphism in $\mathcal W$ is invertible exactly when its action
on cohomology is invertible.

**Proof.** Necessity follows by applying $H$. Lift the inverse graded
intertwiner by ⟨1⟩3 / ⟨2⟩1. Both products differ from identities by
elements $u$ of the ideal, so each product has inverse $1-u$ when written
$1+u$, by ⟨1⟩3 / ⟨2⟩3. This gives a left and a right inverse and they
coincide. In particular every strict quasi-isomorphism becomes invertible.

**⟨1⟩5.** Every class from $C$ to $D$ in $\mathcal W$ is a strict map
from a single replacement $R C$ followed on the source side by the inverse
of a strict quasi-isomorphism $\varepsilon_C:R C\to C$.

**Proof.** Introduce a formal symbol $t$ of degree zero and set
\[
 (RC)^j=C^j[t]\oplus C^{j+1}[t],\quad
 d_R(x,y)=(d_C x+(t-F)y,-d_C y),\quad F_R=t,\quad
 \varepsilon_C(x,y)=\sum_{m\ge0}F^m x_m,
\]
where $x_m$ denotes the polynomial coefficient. Every individual vector
uses finitely many coefficients.

> **⟨2⟩1.** This is a complex and $\varepsilon_C$ is a strict
> quasi-isomorphism.
>
> **Proof.** Commutation of $F,d_C$ gives $d_R^2=0$ and the strict map
> equations. In each degree $t-F$ is injective by leading coefficient,
> and its image is the kernel of evaluation at $F$ by
> $t^m-F^m=(t-F)\sum_{j=0}^{m-1}t^j F^{m-1-j}$.
> The kernel complex of $\varepsilon_C$, in coordinates $x=(t-F)u$,
> has differential $(u,y)\mapsto(du+y,-dy)$ and contraction
> $(u,y)\mapsto(0,u)$. The evaluation has the unweighted cochain
> section $x\mapsto(x,0)$ using constant polynomials. Thus its
> cohomology map is an isomorphism.
>
> **⟨2⟩2.** As complexes of maps, strict graded intertwiners $RC\to D$
> with the Hom differential identify with the pair complex of ⟨1⟩1.
>
> **Proof.** A degree-$j$ intertwiner is determined by its values on the
> two constant inputs. Write it as
> \[
> L_{a,b}(x,y)=\sum_m G^m\big(a x_m+(-1)^j b y_m\big).
> \]
> Substitution of $d_R$ in $d_D L-(-1)^j L d_R$ gives first coefficient
> $\delta a$ and second coefficient $(-1)^{j+1}(T a-\delta b)$.
>
> **⟨2⟩3.** For a degree-zero cycle $(a,b)$ the strict class of $L_{a,b}$
> in $\mathcal W$ equals $(a,b)\varepsilon_C$.
>
> **Proof.** Put $r(x,y)=\sum_m\sum_{u+v=m-1} G^u b F^v x_m$, with
> nonnegative indices. On $x_m$ telescoping $Ta=\delta b$ gives
> $\delta r=G^m a-aF^m$ as a coefficient. On $y_m$ the two contributions
> from $(t-F)y$ leave $G^m b$. Also $G r-r t=-b\varepsilon_C$.
> Thus $(L_{a,b},0)-(a,b)\varepsilon_C=\partial(r,0)$.
>
> **⟨2⟩QED.**
>
> **Proof.** By ⟨2⟩1 and ⟨1⟩4 the right factor in ⟨2⟩3 is invertible.
> Steps ⟨2⟩2–3 also show that two strict cochain maps out of $RC$ give
> the same $\mathcal W$ class exactly when they are strictly equivariantly
> cochain homotopic.

**⟨1⟩6.** $\mathcal W$ has the universal property of the localization.

**Proof.** Let $J$ be any functor out of the strict category that sends
strict quasi-isomorphisms to isomorphisms.

> **⟨2⟩1.** $J$ identifies strictly equivariantly cochain-homotopic maps.
>
> **Proof.** If $g-f=d h+h d:C\to D$ with $h$ equivariant, use the
> contractible complex $T^j=C^j\oplus C^{j+1}$ with differential
> $(x,y)\mapsto(d x+y,-d y)$ and diagonal update. The two inclusions
> $x\mapsto(x,0)$ and $x\mapsto(x,(x,0))$ into $C\oplus T$, with the
> first $0$ denoting a zero pair, have the same image under $J$ since
> they split the projection, a strict quasi-isomorphism. The strict
> cochain map $(w,(x,y))\mapsto f w+(g-f)x+h y$ restricts to $f,g$.
>
> **⟨2⟩2.** There is only one possible extension on a class $\alpha$
> from $C$ to $D$, and it is well defined.
>
> **Proof.** Write $\alpha=L\varepsilon_C^{-1}$ by ⟨1⟩5. The value
> must be $J(L)J(\varepsilon_C)^{-1}$. The last assertion of ⟨1⟩5
> and ⟨2⟩1 prove independence of $L$. For a strict arrow $f$ one may
> take $L=f\varepsilon_C$.
>
> **⟨2⟩3.** This prescription preserves composition.
>
> **Proof.** For $\beta=M\varepsilon_D^{-1}$ out of $D$, apply ⟨1⟩5
> to $\varepsilon_D^{-1}\alpha:C\to RD$ and choose a strict
> $N:RC\to RD$ representing it after precomposition with $\varepsilon_C$.
> Then $\varepsilon_D N=L$ in $\mathcal W$, so
> $J(\varepsilon_D)J(N)=J(L)$ by ⟨1⟩5 and ⟨2⟩1.
> The composite is represented by $M N$ out of $RC$. Substitution gives
> $J(M)J(\varepsilon_D)^{-1}J(L)J(\varepsilon_C)^{-1}$ as required.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 and ⟨1⟩4 prove the universal property, including
> identities. Natural transformations also extend since commuting squares
> for isomorphisms imply the squares for their inverses.

**⟨1⟩7.** Tensor, graded symmetric powers and extension descend with their
composition and comparison maps.

**Proof.** A strict quasi-isomorphism remains one after tensoring by a
complex by the direct representative and homotopy computation in P07.3
⟨1⟩5. That computation uses neither characteristic zero nor an endpoint
of the cochain grading. Apply ⟨1⟩6 to each variable. The interchange
square extends from strict arrows since it remains true for inverses of
isomorphisms and composites. The same applies to the associator, unitors
and signed permutations. In characteristic zero, P07.3 ⟨1⟩3–4 shows that
$S$ preserves quasi-isomorphisms in each charge and length. Alternatively
the average splitting is natural and survives the localization. Field
extension preserves quasi-isomorphisms by extending vector-space sections.
Replacing $F$ by $F^s$ leaves the underlying complex unchanged. All these
strict operations commute in their indicated variables on pure tensors
and composites, so the comparisons descend by ⟨1⟩6. In particular the
two successive extensions $s,t$ give the single extension $st$ on maps
as well as objects.

**⟨1⟩8.** On cut laws the equivalence reduces to the primitive one.

**Proof.** By P07.2 ⟨1⟩4–8, $S$ and $P$ are inverse up to the canonical
merge map on strict laws with differential. P07.3 ⟨1⟩4–5 identifies
cohomology with the free law on primitive cohomology as a cut law.
Thus a quasi-isomorphism of primitives gives one on laws, and applying
proper-cut kernels to an isomorphism on cohomology gives the converse
by P07.2 ⟨1⟩5. Both functors and the comparison identities therefore
descend by ⟨1⟩6. The proofs cited in this step work unchanged with integer
cochain degrees, since the finite truncation uses positive charge and
the signs use only parity.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–6 compute the localization and the exact ambiguity.
Step ⟨1⟩4 and the lifting statement give the isomorphism classification,
including comparison to a complex with zero differential and the induced
update. Steps ⟨1⟩7–8 give functorial operations and the version retaining
all cuts.

## Diagnostics and limits

* Let $C$ have one line in each of degrees zero and one with zero
  differential and identity update. In ⟨1⟩3 the left term is $k$ because
  $T_H=0$. Maps $(1,b)$ with different degree-lowering $b$ act identically
  on all survivor vectors yet are distinct in the localization. Composing
  two gives $(1,b+b')$. The missing map data persist even after all
  multiplicities of the objects are known.
* The theorem uses **one** update. An entire correspondence diagram with
  assigned strict commutations is additional data. Objectwise choices of
  lifts need not obey its relations. The test for strict simultaneous
  representatives remains P07.3 ⟨1⟩2. The quotient here is a category of
  homotopy classes. It makes no claim to determine all higher homotopies
  of arbitrary diagrams.
* The replacement uses formal polynomials of unbounded degree and is
  algebraic. It is not a finite instrument for the laboratory.
