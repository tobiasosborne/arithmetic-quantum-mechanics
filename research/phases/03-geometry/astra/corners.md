# Can we cancel the redundancy without knowing its factors?

**P03.3 · proposed · Astra 6.3 · 2026-12-29 · v1.**
The finite product part of `P03.triple@1`. Definitions, notation and
hypotheses of [P03.2](isolation.md) at `9b4ad57`, steps 1–7, and its
dependency [P03.1](cycles.md) at `dee9d84`, steps 1–6. Keep $r=3$.

## Contract

**Inputs.** In addition to (E) impose the following test on the unknown
symmetric product, to be verified on a candidate by finite group operations.
All endomorphisms below are additive. Require
\[
 \tag{S}
 m(av,w)=m(v,dw)\ \ (\forall v,w)\quad\Longrightarrow\quad a=d.
\]
Let $R$ be the set of such self-adjoint $a$. Require also
\[
 \tag{U}
 m(av,w)=a_U m(v,w)
\]
for some endomorphism $a_U$ of $U$ for each $a\in R$. The existence of
$R$, its ring structure and the action are intrinsic. No assumption of
freeness, a ground field, a half-diagonal or a marked copy of $V$ is used.

**Output.** The image test in step 8 is necessary and sufficient on the
raw readings of P03.1. It reconstructs $(V,U,m)$ uniquely up to simultaneous
additive isomorphisms preserving the product. A match induces a *canonical
class* of isomorphisms $(\alpha,\beta)$ up to
\[
       (\alpha,\beta)\longmapsto
       (u\alpha,u^2\beta),\qquad u\in (R')^\times.
\]
Every such product isomorphism lifts. The kernel and all physical matches
are specified in steps 7–9. Choices of representatives form a groupoid
with composition of changes of coordinates. All tests are finite. The
word ‘match’ means an isomorphism as in P03.1, with conjugation separately
specified. More general pullbacks are a separate operation.

## Proof

**⟨1⟩1.** $R$ is a unital commutative ring acting faithfully on $V$.
Condition (U) makes $U$ an $R$-module and $m$ an $R$-bilinear map.
Products of generating global sections with $V=H^0(X,L)$ and $U$ the
additive span of products satisfy (S) and (U) with
$R=\Gamma(X,\mathcal O_X)$.

**Proof.** Addition, negation and identity are immediate from the adjoint
identity. For $a,d\in R$, $ad$ has adjoint $da$, so (S) implies $ad=da$
and closure. Faithfulness on $V$ is by definition. Because products
generate $U$, (U) forces uniqueness and hence the ring action by testing
sums and compositions on products. For the assertion on sections use the
following argument, valid also for infinite groups.

> **⟨2⟩1.** If $m(av,w)=m(v,dw)$ for all sections, then $a$ and $d$
> are multiplication by the same global function.
>
> **Proof.** On the open where a section $s$ generates $L$, use $v=w=s$
> to identify $(as)/s=(ds)/s$. Then use successively $v=s$ and $w=s$
> to see that this function multiplies every section as asserted. On an
> overlap the functions agree by testing on a generating section. Glue
> on the cover provided by generation.
>
> **⟨2⟩2. QED.** Conversely every global function acts this way on all
> sections and preserves the span of products. Generation makes this
> representation faithful. This proves both conditions and the scalar
> identification.

**⟨1⟩2.** On the recovered $E$ form
\[
 \mathcal A=\{s\in\operatorname{End} E:
       \exists\,s^*,\ b(se,f)=b(e,s^* f)\text{ for all }e,f\}.
\]
It is intrinsically a ring with involution. In model coordinates
$\mathcal A=R\times R$ acting by the same scalar on every row and the
same possibly different scalar on every column. The involution exchanges
the two scalars.

**Proof.** The radical vanishes by P03.2 step 5, so the adjoint is unique.
Symmetry makes taking adjoints involutive and composition reversing.
Write $s,s^*$ in coordinate blocks relative to $B,C$.

> **⟨2⟩1.** Both maps preserve $B$ and $C$.
>
> **Proof.** Test two pure row inputs in distinct rows $i,k$. The left
> output can lie only in row $k$, the right only in row $i$. They vanish.
> Each component sent from row $i$ into the column side therefore pairs
> trivially against arbitrary elements of $V$ and vanishes by (E). Vary
> $i,k$, interchange $s,s^*$, and repeat with columns.
>
> **⟨2⟩2.** There is no mixing within either side.
>
> **Proof.** Test row $i$ and column $j$. Equality is possible only at
> entry $(i,j)$. Off that entry the two sides test off-diagonal blocks
> against arbitrary elements of $V$, so those blocks vanish. Interchange
> the arguments for the other two sets of blocks.
>
> **⟨2⟩3. QED.** At entry $(i,j)$, (S) identifies the row block of $s$
> with the column block of $s^*$ in $R$ for every $i,j$. The other pair
> works the same way. All such pairs act by the adjoint identity, proving
> the formula.

**⟨1⟩3.** Choose any idempotent $p\in\mathcal A$ with $p^*=1-p$.
The restriction $M$ of $b$ to $pE\times(1-p)E$ is the rectangular
array product $M(x,y)_{ij}=m(x_i,y_j)$ up to isomorphism. It generates
$H$, and $q(e)$ equals $b(pe,(1-p)e)$ independently of this choice.

**Proof.** Such idempotents are precisely $(a,1-a)$ with $a^2=a$ in $R$.
The decomposition by $a,1-a$ splits both modules and products, since
$a(1-a)=0$. On the first part take the displayed order and on the
second part interchange sides and transpose the output array. Symmetry
of $m$ gives the same product. The formula for $q$ follows in either
order. Generation follows from P03.2 step 5.

**⟨1⟩4.** On the resulting first side compute the ring
\[
 \mathcal L=\{u:\exists\,k_u\in\operatorname{End}H,\
                  M(ux,y)=k_u M(x,y)\ \forall x,y\}.
\]
It is $M_r(R)$ in the displayed coordinates, acting by row operations.
The corresponding second ring $\mathcal R$ is $M_r(R)$ acting by column
operations. The two induced actions on $H$ commute.

**Proof.** The endomorphism on $H$ is unique by generation, so defines
an action. Test the $i$th component of $u$ on input row $k$ with a pure
column $j$. If $u_{ik}=c$ then $m(cv,w)$ is a fixed additive image of
$m(v,w)$, obtained by including entry $(k,j)$ and extracting $(i,j)$.
By symmetry it equals $m(v,cw)$. Thus $c\in R$. Conversely (U) implements
each matrix by the same row operations on $H$. Exchange the two sides
for columns. Commutativity of $R$ gives commutation on $H$.

**⟨1⟩5.** Choose a full set of $r$-by-$r$ matrix units in each of
$\mathcal L,\mathcal R$ with diagonal sum the identity. All such choices
are conjugate within the corresponding unit groups.

**Proof.** It is enough to work in $M_r(R)$ with any one set $(e_{ij})$.

> **⟨2⟩1.** Modulo every maximal ideal of $R$ the images of the
> diagonal units have rank one.
>
> **Proof.** They are a direct decomposition of the $r$-dimensional
> vector space into $r$ mutually isomorphic spaces by the matrix unit
> identities.
>
> **⟨2⟩2.** There is $v\in e_{11}R^r$ nonzero modulo every maximal ideal.
>
> **Proof.** There are only finitely many maximal ideals. For each
> $\mathfrak m$ choose a vector with nonzero first projection there.
> Multiply it by a product of elements, one from every other maximal
> ideal but outside $\mathfrak m$. At $\mathfrak m$ this remains nonzero
> after projection, and it vanishes modulo every other maximal ideal.
> Sum these projected vectors. Empty products equal $1$.
>
> **⟨2⟩3. QED.** The columns $e_{i1}v$ form a basis modulo every maximal
> ideal by ⟨2⟩1–2. Their determinant is a unit, since every nonunit
> belongs to a maximal ideal. In this basis the chosen units are the
> standard ones.

**⟨1⟩6.** The two first diagonal corners with their restricted product
recover $m$ up to isomorphism.

**Proof.** Step 5 reduces to the standard first row and first column.
Use as output the subgroup spanned by their products, a single copy
of $U$. Choose any additive identification $j$ from the first input
corner to the second for which $M(v,jw)$ is symmetric. Such an
identification exists in the standard model. There it satisfies
$m(v,jw)=m(jv,w)$, so $j\in R^\times$ by (S) and invertibility
(the inverse is self-adjoint by substitution). Multiplication by $j$
on $U$ identifies this new product with $m$. No nonunit can occur.

**⟨1⟩7.** Every isomorphism of recovered pairings is obtained by a
componentwise product isomorphism, row and column changes in
$\mathrm{GL}_r(R')$, and an interchange of sides on any idempotent
part with transpose there. Its class of product isomorphisms modulo
$(u,u^2)$ is unique and functorial.

**Proof.** Transport the orientation and the two systems of matrix units
by the given isomorphism.

> **⟨2⟩1.** After a target interchange and row and column changes one
> may suppose all these choices match the standard choices.
>
> **Proof.** Steps 2–5 identify the rings by conjugation under the given
> isomorphism. Step 3 corrects the orientation. Step 5 corrects matrix
> units independently on the two sides, with the corresponding invertible
> transformations on the output from step 4.
>
> **⟨2⟩2.** In these coordinates the isomorphism is given by the same
> additive isomorphism $\alpha$ in each row, another $\delta$ in each
> column and a single isomorphism $\beta_0$ in every output entry.
>
> **Proof.** Commuting with the diagonal matrix units fixes the supports,
> and the other units transport the restrictions between supports. Apply
> generation to the output, or use its two matrix unit actions.
>
> **⟨2⟩3.** After one more scalar column change it is the componentwise
> lift of a product isomorphism.
>
> **Proof.** The equation
> $m'(\alpha v,\delta w)=\beta_0 m(v,w)$ is symmetric in $v,w$.
> Thus $u=\delta\alpha^{-1}$ is in $(R')^\times$ as in step 6.
> Take $\beta=u_U^{-1}\beta_0$ and use $\alpha$ on both sides.
>
> **⟨2⟩4.** Two such lifts differ by these array operations precisely
> when their product isomorphisms differ by $(u,u^2)$.
>
> **Proof.** The array operations form a group since component
> interchanges just exchange the respective component matrix changes.
> A componentwise lift preserving the standard sides cannot use a
> nonzero interchange, by faithfulness on $V'$. A matrix acting as
> one common map on every coordinate must be scalar by testing pure
> inputs and using the same faithfulness. The common map on the other
> side is then the same scalar. Generation forces its square on $U'$.
> Conversely these scalar matrices are allowed.
>
> **⟨2⟩5. QED.** Every product isomorphism conjugates $R$ to $R'$ by
> the defining identity and transports the actions by (U). It therefore
> transports the array group into the target array group. This proves
> compatibility with composition and identities as well as uniqueness.

**⟨1⟩8.** There is an exact image test, including lower terms in $h$.

**Proof.** Apply P03.1 with the cubic test and P03.2 steps 4–5. Reject
nonunique maxima or failed pairing requirements. Use steps 2–6 as
finite searches for an orientation, matrix units and a symmetric
identification. Check (E), (S), (U), finite sizes and generation explicitly
on the extracted product. Rebuild the three bases. Require a match to the
entire measured law by P03.1 steps 3–5, trying all finite choices if
necessary. Failure excludes the model by steps 1–6 and P03.2. Success
gives a witness by construction. Step 7 identifies the products from
any two witnesses. Equality of third differences alone is not this test.

**⟨1⟩9.** The remaining physical match parameters have the following
exact description for the standard forward models. Write $L:E\to E'$,
$N:H\to H'$ for a pairing isomorphism of step 7 and choose the role
sign $\epsilon$ of P03.1. Let $D:Z\to Z'$ be specified by
$(Dz)(Nw)=z(w)^\epsilon$. All allowed coordinate bijections are
\[
       (e,z)\longmapsto(Le,Dz+d(e)+z_0),\qquad
       (d(e)+z_0)(q'(Le))=1\quad(\forall e),
\]
where $d:E\to Z'$ is additive and $z_0\in Z'$. Add the free carrier
character of P03.1 step 5. Conjugation of the source contributes one
additional sign in the formula for $D$.

**Proof.** P03.2 fixes the block triangular linear part and its action
on $Z$. Step 3 forces $q'(Le)=Nq(e)$. If a translation $e_0$ also
appears in the first component, compare the phase ratio of P03.1 step 5
at $(e,z),(e,0),(0,z),(0,0)$. A character times constant has mixed
ratio one. The mixed ratio here is $(Dz)(b'(Le,e_0))$. Separation and
the trivial radical give $e_0=0$. The remaining ratio is exactly the
displayed evaluation. It is $1$ on either pure side since $q$ vanishes
there, and it is independent of $z$. A character times constant with
these values must be identically $1$. Conversely the equation implies
the full phase test. Every $L,N$ has a lift by taking $d=0,z_0=0$.
Complex conjugation inverts $h$ and hence changes the required sign.

**⟨1⟩10. QED.** Steps 1–8 prove recovery, both image directions and
functorial uniqueness. Step 9 together with step 7 gives the whole
physical fibre. In particular the kernel over the identity product
class consists exactly of array operations, the stated allowed signs,
translations and shears, and the free character, with ambient scalar
already divided out.

## Tests and open extension

A product with nonzero radical fails (E) on a cyclic subgroup. A phase
with the same cubic difference but outside the affine orbit fails step 8.
A component interchange composed with a second interchange on another
part swaps on their symmetric difference. This follows by the two
idempotent splittings in step 3 and tests the case of disconnected schemes.
Step 5 used finiteness of the set of maximal ideals. Over arbitrary rings
one must allow nonfree line summands or change the experiment. No such
cancellation is silently applied here.
