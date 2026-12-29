# What does simultaneous finite descent reconstruct?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Connected finite étale part of P10.descent@1. The proof follows the
interpolation method of [Harari–Stix D4](density.md#sources), retaining
all the frame choices used in the experiments.

## Source and input dictionary

**E1.** The Stacks Project [§58.6](https://stacks.math.columbia.edu/tag/0BQ8),
HTML read locally 2026-12-29,
`ba1dbd9109a2cdca039e86cf52c53c0d06acd632194bc03c4ec81c60b7517e1e`.
Definition 58.6.1, Theorem 58.6.2(1)–(3) and Lemma 58.6.3.
For a connected scheme the fibre functor gives finite continuous
sets of its profinite automorphism group. A change of point gives a
path unique up to the action of that group. Pullback of covers acts
by restriction, and for fields the group is absolute Galois.
No identification of $\pi_1(X_{K_v})$ with a fibre product is used.

**E2.** [Poonen Q](sources.md#q--arithmetic-points), same version and hash.
§2.6.3, pp. 49–50 / 63–64 for adelic points and restricted topology.
Theorems 3.2.1 and 4.3.7, pp. 58, 101–102 / 72, 115–116 with
Table 1, p. 302 / 316 for spreading finite morphisms and descent
of finite and étale. Definition 6.5.1 and Remark 6.5.2, p. 179 / 193,
§6.5.6 and Example 6.5.12, pp. 182–183 / 196–197, Theorem 8.4.1,
p. 240 / 254, and §8.5.2, pp. 246–247 / 260–261. These specify
right torsors, twisting and the order of the existential choices in
the finite étale and étale–Brauer tests. Use only finite étale groups.
The fixed-lift fibre and action formulas are checked below.

**Conventions.** Write $\Gamma$ and $i_v:\Gamma_v\to\Gamma$ as in
P10.8. For a connected $X/K$ choose a geometric base point and write
$F:\mathrm{FEt}(X)\to\mathrm{FinSet}$ for its fibre functor,
$\Pi=\operatorname{Aut}(F)$ and $p:\Pi\to\Gamma$ for the structure
map with compatible geometric identification on the base.
$\Delta=\ker p$. For a finite $\Gamma$-group $A$, actions below are
through the given finite coefficient quotient
$\theta:\Gamma\to H$. A right $A$-torsor $Y\to X$ has geometric
fibre identified with $A$ by a chosen element, giving the action
$$
 h\cdot a=f(h)\,{}^{p h}a\qquad (h\in\Pi,\ a\in A).
$$
A global right $A$-torsor with cocycle $z:\Gamma\to A$ similarly has
fibre $A_z$. Define the twist $Y^z$ by the fibre of right equivariant
bijections $A_z\to F(Y)$, with the induced action. For
$x\in X(\mathbb A_K)$ write $x\in X(\mathbb A_K)^{\mathrm{et}}$
if for every finite étale group and torsor $Y$ there is some $z$
and an adelic lift to $Y^z$. For the étale–Brauer set also require
the lift to lie in $Y^z(\mathbb A_K)^{\mathrm{Br}}$. Choices may
a priori depend on $Y$.

## P10.10 · Framed interpolation

**Inputs.** An arbitrary **connected** separated finite-type $X$
over a global field $K$, and a fixed actual adele $x$. Restrict
every cover to $x_v$. After compatible paths, let
$\ell_v:\Gamma_v\to\Pi$ denote the resulting homomorphism,
$p\ell_v=i_v$. Existence of the compatible paths follows in ⟨1⟩1.
Arithmetic evaluation and finite presentations of the tested actions
are explicit hypotheses in any physical application.

**Output.** The following conditions are equivalent.

1. For every finite quotient $q:\Pi\twoheadrightarrow Q$ the
   constant $Q$-torsor with fibre $Q$ and action by left multiplication
   through $q$ admits an adelic lift of $x$ on some twist.
2. $x\in X(\mathbb A_K)^{\mathrm{et}}$.
3. There exist a continuous section $s:\Gamma\to\Pi$ of $p$ and
   frames $a_v\in\Delta$ with
   $\ell_v=a_v (s i_v)a_v^{-1}$ for all $v$.
4. There is a functor $\mathcal F:\mathrm{FEt}(X)\to
   \mathrm{FinSet}_\Gamma$ identified with the identity on base
   covers, and natural isomorphisms
   $\mathcal F|_{\Gamma_v}\simeq x_v^*$ inducing the given base
   identification. The identifications, including on maps, are part
   of this output.

For fixed geometric choices, the groupoid in 4 is equivalent to the
action groupoid in 3 by
$b:(s,(a_v))\mapsto(b s b^{-1},(a_v b^{-1}))$, $b\in\Delta$.
This action is free with a marked local comparison. Without the
local comparison arrows a section has automorphisms
$C_\Delta(s(\Gamma))$. All the displayed data in 3 form a compact
space with the finite-quotient topology on actions and frames.
No assertion identifies a section with a rational point.

**Dependencies.** E1–2, [P10.8](density.md#p108--conjugacy-density-and-the-common-kernel)
at 2ea9ba4, ⟨1⟩1–5, and [P10.9](linked.md#p109--transporter-experiment)
at c59997d, ⟨1⟩1–5 on the stated finite operational domain. In
particular, local Galois maps are those of all completions. D4 is
method attribution, without importing a characteristic-zero comparison
over local base extensions.

**⟨1⟩1.** The map $p$ is onto, and the paths can be taken over the
chosen base identifications.

**Proof.** By E1 any initial path gives the required local map up to
conjugation on $\Gamma$.

> **⟨2⟩1.** In each finite quotient $R$ of $\Gamma$, the image $U$
> of $p$ equals $R$.
>
> **Proof.** By P10.8 and the initial paths every element of $R$
> lies in a conjugate of $U$. The union has size at most
> $1+[R:U](|U|-1)$ since each conjugate contains identity. This
> is smaller than $|R|$ unless the index is one.
>
> **⟨2⟩2.** Each discrepancy of a path on the base can be removed.
>
> **Proof.** The compact image of $\Pi$ in $\Gamma$ is closed and
> dense by ⟨2⟩1. By E1 the discrepancy is an element of $\Gamma$,
> so lift its inverse to $\Pi$ and adjust the path.
>
> **⟨2⟩QED.** The corrected paths have $p\ell_v=i_v$ and differ
> by elements of $\Delta$.

**⟨1⟩2.** The twist test is exactly the joint transporter test on
the cocycle graphs at each place.

**Proof.** Fix $A,Y,z$ in the conventions.

> **⟨2⟩1.** The torsor and twist are described by the stated
> finite actions.
>
> **Proof.** A right torsor is finite étale by E2, since this is
> true on a trivializing faithfully flat cover. Its right action
> obeys $h(y a)=h(y)\,{}^{p h}a$ by E1. Choosing $y$ gives $f$
> with the cocycle identity by comparing two successive actions.
> Conversely the displayed action defines a finite étale object
> by E1, with nonempty fibre and the right-torsor isomorphism
> $(y,a)\mapsto(y,ya)$ on fibres, hence on covers. The contracted
> product with the inverse of $A_z$ is the equivariant-bijection
> cover, since a pair of fibre elements determines the unique
> equivariant map carrying the second to the first, unchanged by
> diagonal right translation.
>
> **⟨2⟩2.** A local lift of $x_v$ to $Y^z$ is exactly a frame
> $t\in A$ with
> $$
> f(\ell_v(g))\,{}^{i_v(g)}t=t\,z(i_v(g))\qquad (g\in\Gamma_v).
> $$
>
> **Proof.** The equivariant map sending $1$ to $t$ is left
> multiplication by $t$. It is a point over $K_v$ exactly when it
> commutes with the two actions by E1. Written for the two graphs in
> $A\rtimes H$, this is precisely P10.9 with target the graph of
> $f\ell_v$ and source that of $z i_v$, both over $\theta i_v$.
>
> **⟨2⟩3.** All choices of such local lifts form the full product
> of finite local sets as an adelic fibre, with its product topology.
>
> **Proof.** More generally, spread a finite cover as a finite map
> after excluding finitely many places using E2. At every remaining
> integral $x_v$, a lift over the fraction field is integral.
> Indeed the pullback is finite over $\mathcal O_v$ and all images
> of elements in its algebra are integral, so belong to
> $\mathcal O_v$. Thus all choices meet the same adelic tail.
> The analytic topology on each finite fibre is discrete since
> the ambient separated variety has closed diagonal in local
> coordinates. Restricting the basic opens of E2 gives exactly
> product opens, since outside a fixed finite set each tail
> condition is automatic.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 identify the actual twists, frames and
> adelic lifts. Testing the finite joint image suffices by P10.9,
> ⟨1⟩3. Its success probability is not the probability of satisfying
> tests at infinitely many places.

**⟨1⟩3.** Condition 1 gives a continuous homomorphism $u:\Gamma\to\Pi$
and $b_v\in\Pi$ with $u i_v=b_v\ell_v b_v^{-1}$.

**Proof.** Use all finite quotients of $\Pi$, indexed by open normal
subgroups, with their canonical quotient maps.

> **⟨2⟩1.** For each quotient $q$, the possible continuous
> homomorphisms $u_q:\Gamma\to Q$ matching $q\ell_v$ locally up to
> conjugacy at every place form a nonempty finite set.
>
> **Proof.** Nonemptiness is condition 1 and ⟨1⟩2 with trivial
> action on $Q$. Finiteness of actual maps is P10.8, ⟨1⟩5.
>
> **⟨2⟩2.** One can choose these homomorphisms and conjugators
> $b_{v,q}\in Q$ simultaneously so that all quotient maps carry
> the choices to one another.
>
> **Proof.** Use the product of the finite sets in ⟨2⟩1 and the
> finite frame sets $Q$. Each intertwining or transition condition
> is closed. Every finite sublist holds by projection from the
> quotient by the intersection of its finitely many kernels, with
> witnesses as in ⟨2⟩1. For clarity, the finite-intersection
> argument for such a product is to enlarge the collection of
> closed constraints to a maximal family with the finite-intersection
> property, using choice (unions of chains preserve that property).
> On each coordinate one singleton cylinder must belong, since
> otherwise finitely many constraints exclude each possible value.
> The selected tuple lies in every closed constraint, as otherwise
> a finite cylinder about it would miss that constraint.
>
> **⟨2⟩3.** The compatible system has the indicated limit.
>
> **Proof.** $\Pi$ is profinite, so a coherent family of values in
> the finite quotients has a unique value in $\Pi$. The compatible
> maps give a homomorphism since every finite projection does.
> Preimages of basic opens are open by continuity at the finite
> levels. The same inverse limit constructs all $b_v$ and gives
> the equations by separation.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–3. No surjectivity of transition maps
> between solution sets was needed.

**⟨1⟩4.** The homomorphism of ⟨1⟩3 can be corrected to give 3.

**Proof.** Set $\phi=p u$. The following is the D4 correction.

> **⟨2⟩1.** $\phi$ carries each $\gamma$ to a conjugate of itself.
>
> **Proof.** This holds on the union of conjugates of local images
> by ⟨1⟩1 and ⟨1⟩3. The conjugacy relation is closed, being the
> image of the compact group square by $(h,g)\mapsto(g,hgh^{-1})$.
> Apply P10.8 and continuity.
>
> **⟨2⟩2.** $\phi$ is a topological automorphism.
>
> **Proof.** By ⟨2⟩1 its kernel is trivial and for any open normal
> $U$ one has $\phi^{-1}(U)=U$. The induced injection of the
> finite quotient into itself is surjective. Thus the image is
> dense and compact, hence full. A continuous bijection between
> compact Hausdorff spaces is a homeomorphism.
>
> **⟨2⟩3.** Set $s=u\phi^{-1}$,
> $a_v=b_v^{-1}s(p b_v)$. These give the required frames.
>
> **Proof.** Then $ps=1_\Gamma$ and $p a_v=1$. From ⟨1⟩3,
> $\phi i_v=(p b_v)i_v(p b_v)^{-1}$. Thus
> $s i_v=s(p b_v)^{-1}(u i_v)s(p b_v)$, and substitution of
> $a_v$ gives 3.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 establish the section and its relative
> rather than absolute frame constraint.

**⟨1⟩5.** Condition 3 implies 2, and 2 implies 1.

**Proof.** Given 3, for each torsor take $z=f s$ and
$t_v=f(a_v)$. Since $ps=1_\Gamma$, $z$ is a cocycle. Apply the
cocycle formula to $\ell_v(g)a_v=a_v s(i_v(g))$ using $p a_v=1$.
It gives exactly ⟨1⟩2 / ⟨2⟩2. These lifts are adelic by ⟨1⟩2 /
⟨2⟩3. Constant quotient torsors are among those of 2.

**⟨1⟩6.** The groupoids described by 3 and 4 are equivalent.

**Proof.** Consider functors in 4 with isomorphisms respecting all
displayed identifications.

> **⟨2⟩1.** A section gives such a functor.
>
> **Proof.** On each underlying fibre $F(Y)$ use the action through
> $s$. All maps are equivariant. On base covers use $ps=1_\Gamma$.
> The comparison at $v$ is action by $a_v$ in the chosen coordinates,
> equivariant by 3. Finite limits and disjoint unions are respected
> on the underlying sets and actions.
>
> **⟨2⟩2.** Conversely every such functor can be framed by $F$
> over its given identification on base covers.
>
> **Proof.** Choose any one of the local isomorphisms, forget its
> group action and compose with the already chosen path back to $F$.
> This is a natural framing over the base. The global action in this
> framing is a map to $\operatorname{Aut}(F)=\Pi$ whose projection
> is identity. It is continuous since the action on every finite
> fibre is continuous and these evaluations define the topology.
> All the local isomorphisms in these frames are in $\Delta$ by
> the base condition, and their equivariance gives 3.
>
> **⟨2⟩3.** The arrows are exactly the indicated $b\in\Delta$.
>
> **Proof.** By E1 a natural set isomorphism in these coordinates
> is in $\Pi$, and fixing the base places it in $\Delta$.
> Equivariance gives $s'=bsb^{-1}$. The comparison triangles give
> $a'_v b=a_v$. Conversely these equations give all the required
> triangles. Composition is multiplication. Automorphisms fixing
> even one $a_v$ are trivial. With no $a_v$ marked only the
> centralizing condition remains.
>
> **⟨2⟩QED.** Step ⟨2⟩1 is essentially surjective by ⟨2⟩2 and fully
> faithful by ⟨2⟩3. This also accounts for the dependence on the
> auxiliary framing.

**⟨1⟩7.** The space in 3 is compact.

**Proof.** In the compact product from ⟨1⟩3 / ⟨2⟩2 take the closed
subset defined by all transition and intertwining equations, then
impose $pu=1_\Gamma$ and $p b_v=1$ on every finite projection to
the base. These too are closed. Inverting the $b_v$ gives exactly
the frames in 3. If any candidate set is empty the resulting empty
space is compact.

**⟨1⟩QED.** Steps ⟨1⟩3–5 give equivalence of 1–3. Step ⟨1⟩6
identifies 4 and its full fibre of choices, and ⟨1⟩7 gives compactness.

## Diagnostics and limits

This comparison is uniform over all connected varieties in the input,
including open ones. It concerns a fixed adele. It uses no compactness
of $X(\mathbb A_K)$. Discarding transition maps can retain incompatible
choices. Using arbitrary set maps instead of isomorphisms of the
underlying functors would lose the frame argument in ⟨1⟩6. A point
of an infinite inverse limit is not a finite-length witness, nor is
the existence of the initial homomorphism a gate. The Brauer upgrade
needs a separate proof since the correction in ⟨1⟩4 may change local
lifts on finite covers.
