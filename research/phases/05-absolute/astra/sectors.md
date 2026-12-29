# Which systems glue when their frames are allowed to change?

P05.absolute@1 · P05.20 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## Objects with a form

For each commutative involutive semiring $R$ put $B_m(R)=R[S_m]$,
with involution conjugating coefficients and inverting permutations.
A finite projective right $B$-semimodule here means a retract of some
$B^k$ with columns on the right-module convention (matrices act from the
left). Equivalently it has a finite dual basis $p_i,\lambda_i$ with
$\lambda_i:P\to B$ right-linear and
$x=\sum_i p_i\lambda_i(x)$. The two maps to and from $B^k$ given by
these entries exhibit the retract in either direction.

Define $\mathcal H_R$ to have finite-support lists of finite projective
right $B_m(R)$-semimodules $P_m$ with **nonsingular Hermitian forms**.
On one component a form $h$ is additive in each variable and satisfies
$$
 h(xb,yc)=b^\dagger h(x,y)c,\qquad h(y,x)=h(x,y)^\dagger .
$$
Nonsingularity means $x\mapsto h(x,-)$ identifies $P$ with its dual
$\operatorname{Hom}_{B}(P,B)$ converted to a right module by
$(\lambda b)(y)=b^\dagger\lambda(y)$. This requires no positivity.
Arrows are degreewise right-linear maps, with adjoints defined by the
forms. Coordinate changes in descent are **unitary** isomorphisms.
The unit is the standard degree-zero line and $X$ the standard
degree-one line. Use orthogonal sums.

For homogeneous components of degrees $m,n$ the tensor is
$$
 (P\otimes_R Q)\otimes_{B_m(R)\otimes_R B_n(R)} B_{m+n}(R)
$$
using ordered block inclusion. The form on
$(x\otimes y)\otimes c,(x'\otimes y')\otimes c'$ is
$c^\dagger(h_P(x,x')\boxtimes h_Q(y,y'))c'$ with the same inclusion.
Sum over the pairs of degrees. The symmetry includes the corresponding
block exchange. Coefficient extension tensors over $R$ and transports
the form by $\bar s\,h\,t$ on vectors extended by $s,t$.

## P05.20 · Hermitian descent completion

**Inputs.** All commutative involutive semirings, covers satisfying Hlin
of [P05.19 v1](descent.md), b784f85, and the free and projection categories
$\mathcal A_R,\mathcal K_R$ of [P05.11 v1](universal.md), 104c739.
On a cover $R\to S$, give a local object in $\mathcal H_S$, a unitary
comparison $\theta_{12}$ over $S_2$ and the triple equation of P05.19.
Arrows intertwine the comparisons. A marked descent includes the local
identification. Forgetting the mark retains its full isometry groupoid.

**Output.** $\mathcal H$ is a symmetric monoidal dagger category of
systems with effective descent on objects and arrows for every such
cover and all base changes. The embeddings
$\mathcal A_R\to\mathcal K_R\to\mathcal H_R$ are fully faithful and
respect the named structure. A compatible datum descends in the free
subcategory exactly if each glued degree has a standard orthonormal
basis over $B_m(R)$. It descends in $\mathcal K_R$ exactly if each
glued degree embeds isometrically in a finite standard module.
All $\mathcal H_R$ objects have such a presentation after the one cover
$$
 R\longrightarrow R\times R,\qquad r\longmapsto(r,\bar r),\qquad
                        (a,b)^*=(b,a).                               \tag{10}
$$
Therefore $\mathcal H$ is the effective descent completion of
$\mathcal K$ for these covers, including all gauges. The smaller
subcategory need not have effective descent even over a field.

**Laws.** Full faithfulness is on all degreewise arrows. Descended
isometries and unitary changes compose and tensor. A model in another
system satisfying the same effective descent extends from the projection
charts by gluing, uniquely up to a coherent unitary, provided its
interpretation respects pullbacks and the unitary descent data.
All object assertions are up to isometry with the specified local frame.
No numerical probability interpretation is part of the output.

**Depends.** Local proofs P05.19 v1, b784f85, ⟨1⟩1–6 for semimodule
descent, P05.11 v1, 104c739, ⟨1⟩2–5 for the additive and projection
presentations. No assumption of division by a group order.

**⟨1⟩1.** The two indicated embeddings have the stated images and are
fully faithful.

**Proof.** In one degree the free lists are the standard modules with
form $u^\dagger v$. All arrows between them are the matrices of P05.11.
The range of $p=p^2=p^\dagger$ has nonsingular restricted form. Indeed
any functional on the range extends by $p$ to a row on the full module.
Its adjoint column belongs to the range and represents it. If two such
columns give the same row on the range, applying $p$ to arbitrary
vectors shows the two rows agree everywhere, hence the columns agree.
Maps of ranges are exactly the corners, by composing with the inclusion
and retraction. More generally nonsingular forms give a unique adjoint
since $x\mapsto h_Q(y,Fx)$ is right-linear for each $y$. Its representing
vector is $F^\dagger y$ and uniqueness gives right-linearity and the
dagger laws. Thus an isometry $i:P\to B^k$ has $i^\dagger i=1$ and
range projection $ii^\dagger$, giving the converse image test.

**⟨1⟩2.** An object of $\mathcal H_R$ becomes a projection sector
after (10).

**Proof.** Projection to the first coordinate in (10) is a unital
$R$-linear retraction, so Hlin holds. It need not commute with the
involution. In fact consider any finite projective Hermitian module
over the split coefficient of (10).

> **⟨2⟩1.** Its two module components are in perfect duality.
>
> **Proof.** Write $B=R[S_m]$ with $b^\flat$ inverting group elements
> and fixing coefficients. The split group algebra is $B\times B$ with
> adjoint $(a,b)^\dagger=(b^\flat,a^\flat)$. Its two central idempotents
> add to one and exchange under the adjoint, splitting the module
> as $P^+\times P^-$. Pairings within either part vanish by
> sesquilinearity. The first coordinate of
> $h((0,v),(u,0))$ therefore identifies $P^-$ with the right dual of
> $P^+$ using $\flat$, by nonsingularity. The second pairing is its
> adjoint.
>
> **⟨2⟩2.** Use a finite idempotent $e$ with
> $P^+\simeq e B^k$. Then $(e,e^\flat)$ is a self-adjoint idempotent,
> where matrices include transpose in $\flat$.
>
> **Proof.** A right-linear row on $eB^k$ extends uniquely to a row
> $\lambda$ with $\lambda e=\lambda$. Such rows correspond by
> $\flat$ to columns in $e^\flat B^k$. Under this identification the
> split standard form evaluates the row on the first component and
> its adjoint in the other coordinate, exactly as in ⟨2⟩1.
>
> **⟨2⟩QED.** The identification is unitary onto the indicated range.
> Apply it in all nonzero degrees. No orthonormal basis of the original
> module is required.

**⟨1⟩3.** All modules with unitary overlap data descend with their
module structure and finite projectivity.

**Proof.** Forget forms temporarily. Apply P05.19 to each underlying
semimodule, obtaining $P$ in each degree.

> **⟨2⟩1.** The action descends and so do all equivariant arrows.
>
> **Proof.** The action map $P_S\otimes_S B_m(S)\to P_S$ respects
> the data by linearity of the overlap over $B_m(S_2)$. P05.19 ⟨1⟩6
> descends the map. The two multiplication identities and the unit
> identity hold by faithfulness, and the same test works for every
> arrow. A degree zero after extension was zero by P05.19 ⟨1⟩2,
> so finite support descends.
>
> **⟨2⟩2.** The right-linear dual and a dual-basis tensor descend.
>
> **Proof.** On finite projectives the dual commutes with arbitrary
> coefficient extension. This follows on a free module by the rows
> formula, and passes to a retract by restricting the two splitting
> maps. Transport the dual by precomposition with the inverse overlap
> map. The evaluation pairing descends by ⟨2⟩1 and P05.19. In
> $P_S\otimes_{B_m(S)} P_S^\vee$ the tensor
> $\sum_i p_i\otimes\lambda_i$ is intrinsic, since
> $p\otimes\lambda\mapsto(x\mapsto p\lambda(x))$ is an isomorphism
> onto the endomorphism semimodule. The inverse sends $F$ to
> $\sum_i F(p_i)\otimes\lambda_i$, as the dual basis identity verifies
> on simple tensors. Hence the identity tensor respects the cocycle.
> Scalar extension commutes with the balanced tensor here by sending
> $(s\otimes p)\otimes(t\otimes\lambda)$ to
> $st\otimes(p\otimes\lambda)$, whose inverse puts the coefficient
> on the first term. Descend the invariant tensor as a map from the
> scalar unit by P05.19.
>
> **⟨2⟩3.** The resulting module is finite projective.
>
> **Proof.** Write the descended tensor as a finite sum. Contracting
> its dual entries by the descended evaluation gives $x=\sum p_i
> \lambda_i(x)$ because the equality holds after extension. This is
> the required dual basis. The reverse contraction likewise identifies
> the descended left module with the whole right-linear dual.
>
> **⟨2⟩QED.** This proof uses finite projectivity of the local module,
> and neither flatness nor a subtraction argument over the group algebra.

**⟨1⟩4.** Forms and the dagger descend with no residual choice beyond
unitary coordinate changes.

**Proof.** Transport the dual in ⟨1⟩3 by the involution to a right
module. The isomorphism $x\mapsto h(x,-)$ intertwines the data because
the comparisons are unitary. Its inverse also intertwines. Descend both
by P05.19. Conjugate symmetry, sesquilinearity and the adjoint equation
hold because they do after scalar extension, with injectivity on
elements. Thus the descended module lies in $\mathcal H_R$. Every arrow
compatible with the overlaps descends by ⟨1⟩3, and its adjoint descends
to its adjoint by uniqueness. Isometries and their inverses, when given,
satisfy the same identities after descent. This proves the equivalence
on the descent category and the isometry groupoid. Two descents with
the same marking admit a unique unitary respecting it by full
faithfulness. Without that marking the compatible local automorphisms
are exactly the global ones.

**⟨1⟩5.** The tensor, symmetry and base change laws hold.

**Proof.** The block inclusion preserves involution, so the displayed
tensor form respects balancing in both arguments. The underlying module
is a retract of a finite free module by tensoring the two retracts and
inducing their matrices along the block inclusion. After the split
extension (10), ⟨1⟩2 identifies the tensor form with the restriction of
the standard form by the tensor projection of P05.11. Thus the map to
the dual becomes invertible. It was invertible already because the
inverse between canonical descent data descends by P05.19. The same
check proves unitarity of the associator, unitors and symmetry. Concretely
successive inductions multiply the embedded group-algebra factors in
the final group algebra, with the same ordered blocks for three factors.
The two ways to exchange blocks agree by the permutation relations.
Base extension and induction identify via the same multiplication of
scalar tensors as in ⟨1⟩3 / ⟨2⟩2. On two successive extensions scalars
multiply associatively and the involution conjugates the first entry
of the form. All diagrams thus commute on elementary tensors.

**⟨1⟩6.** This describes the descent completion, with an explicit
non-effective datum in the smaller category.

**Proof.** Any compatible chart interpretation sends a split presentation
from ⟨1⟩2, with its unitary comparisons on overlaps, to a descent datum.
Take its descent in the target. For a different presentation use the
common tensor-product cover, which is a cover by P05.19 ⟨1⟩2.
The two presentations there have the change of frame given by the
identity of the original object. Full faithfulness of the embeddings
makes it an available chart arrow. Descent of that arrow gives a unique
comparison in the target and comparison with a third presentation obeys
the triple law since it does on the common refinement. Arrow, sum,
tensor and unit comparisons follow by the same uniqueness. Natural
transformations respecting the unitary comparison data descend on
their components. This gives existence and uniqueness up to coherent
identification. For unitary-valued comparisons that identification is
unitary.

> **⟨2⟩1.** Over $\mathbb Q$ with trivial involution the degree-zero
> line with form $-xy$ has no isometric embedding into any standard
> finite module.
>
> **Proof.** The squared length of the image of $1$ would be a sum
> of rational squares equal to $-1$.
>
> **⟨2⟩2.** Over $S=\mathbb Q[i]$ with **trivial** involution this
> line has an orthonormal basis, and the comparison is a true unitary
> cocycle.
>
> **Proof.** The map taking the standard generator to $i$ has length
> $-i^2=1$. The cover has the unital linear retraction extracting
> the rational part. In $S_2$ the change from frame one to frame two
> multiplies by $i_2^{-1}i_1$, with $i_j$ in factor $j$. Its square
> is one. On $S_3$ the composite is
> $(i_3^{-1}i_2)(i_2^{-1}i_1)=i_3^{-1}i_1$.
>
> **⟨2⟩QED.** By ⟨1⟩4 this datum has only the displayed Hermitian
> descent up to unitary equivalence. Step ⟨2⟩1 excludes a descent in
> either smaller category. Thus effectivity needs the larger object
> type or a restriction on covers.

**⟨1⟩QED.** Steps ⟨1⟩1–2 identify the subcategories and supply local
presentations for every object. Steps ⟨1⟩3–5 give effective descent with
its laws. Step ⟨1⟩6 gives the universal extension and the failure test.

## Boundary and use

**Adapter.** P01 can keep local isometries, their triple law and their
full automorphism groupoid. P11 can extend a signed or indefinite form
when its particular transport preserves that form, with no inference
that it becomes a positive unitary representation in a chosen complex
embedding. For a genuine probability interpretation additional cover
tests are required. The construction uses fixed finite tensor degrees
per object and gives no topological or infinite-dimensional completion.
