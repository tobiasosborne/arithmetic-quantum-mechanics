# What can be specified before there are scalars?

P05.absolute@1 · P05.11 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## The generator and coefficient conventions

Let $\mathsf B$ have objects $m\in\mathbb N$, homs $S_m$ on a degree
and empty homs between different degrees. Composition is multiplication,
tensor is ordered block sum of permutations, the symmetry exchanges
blocks, the dagger is inversion. There are no chosen zero maps or
addition in $\mathsf B$. Write $X=1$ for one wire, $I=0$ for the empty
list. No scalar carrier is needed to specify this category.

A coefficient $R$ here is a commutative unital semiring with a specified
involution $a\mapsto\bar a$ preserving zero, one, addition and multiplication.
Arrows are unital involution-preserving homomorphisms. Use the same
definitions for rings, with additive inverses. Put
$$
 \mathcal A_R=\operatorname{Mat}_{\oplus}(R[\mathsf B]).
$$
Objects are finite ordered lists of degrees, including the empty
biproduct. A morphism is a rectangular matrix. Its $(j,i)$ entry is
zero for unlike degrees and a finite formal $R$-linear sum of permutations
otherwise. The involution conjugates coefficients, inverts permutations
and transposes the matrix. Tensor distributes over lists, using the
ordered block permutation on each pair of summands. Finite control
ancillas are lists of degree zero. $\mathcal K_R$ is the category of
orthogonal projection sectors $(A,p=p^\dagger=p^2)$ with morphisms
$q\mathcal A_R(A,B)p$ and identity $p$. Tensor and sum take the
corresponding tensor and direct sum of projections. Using all idempotents
instead gives the ordinary idempotent completion with the same corner
formula, without claiming that the inherited adjoint stays in a fixed
corner.

## P05.11 · Universal pure realization on objects and comparisons

**Inputs.** Let $\mathcal D$ be a symmetric monoidal dagger category
with unitary structural maps. For the additive assertion require finite
dagger biproducts and tensor additive in both variables. Concretely a
dagger biproduct has maps $i_j$ with $i_j^\dagger i_l=\delta_{jl}1$,
$\sum_j i_j i_j^\dagger=1$, and the ordinary product and coproduct
properties. Addition is the associated commutative monoid operation on
each hom, with bilinear composition. For the projection assertion require
every self-adjoint idempotent of $\mathcal D$ to split as $uu^\dagger$
with $u^\dagger u=1$. Consider strong symmetric monoidal dagger functors
with unitary structure, preserving the specified sums in the additive
cases, and monoidal natural transformations. Keep arbitrary transformations
or restrict to the unitary ones consistently on both sides.

**Output.** Evaluation on $X$ is an equivalence
$$
 \operatorname{Fun}^{\otimes,\dagger}_{\rm sym}(\mathsf B,\mathcal D)
           \simeq\mathcal D .
$$
For $\mathcal A_R$, and for $\mathcal K_R$ under the extra splitting
hypothesis, evaluation on scalars and $X$ is an equivalence
$$
 \operatorname{Fun}^{\otimes,\dagger,\oplus}_{\rm sym}
                     (\mathcal A_R,\mathcal D)
 \simeq
 \coprod_{\varphi:R\to\operatorname{End}_{\mathcal D}(I)}
                    \mathcal D .                                     \tag{R}
$$
The index maps are coefficient arrows. A component of the right side is
a whole copy of the object-and-arrow category, or its unitary subgroupoid
in the restricted version. Postcomposition changes $Y=F(X)$ by the
target functor and pushes forward the scalar map. Precomposition by
coefficient extension along $R\to S$ restricts the scalar map. The two
operations commute up to their specified structural isomorphisms.

**Depends.** None for (R). Formula (A) of [P05.3 v1](amplitudes.md),
fa9e531, ⟨1⟩2–3 identifies the complex realization with all pure
isometry-natural families under its hypotheses. This identification is
an adapter, not an input to constructing $\mathsf B$.

**⟨1⟩1.** One object $Y\in\mathcal D$ specifies all permutation maps
on its tensor powers.

**Proof.** Write $Y^{[0]}=I,\ Y^{[1]}=Y$ and take right-associated powers.
Use the unitors to merge an empty list and the associators to identify
$Y^{[m]}\otimes Y^{[n]}$ with $Y^{[m+n]}$.

> **⟨2⟩1.** These merges are associative in the monoidal sense.
>
> **Proof.** Define the merge for $m=1,n>0$ by identity. For $m>1,n>0$
> first move the outermost $Y$ to the left of the parentheses and then
> apply $1_Y$ tensored with the merge for $m-1,n$. To compare the two
> merges on three nonempty lists, at $m=1$ both are the associator
> followed by $1_Y$ tensored with the last merger. At $m>1$ the
> pentagon moves the outermost $Y$ past the two mergers, reducing
> the equation to the one for $m-1$ by naturality. With an empty list
> the unitor identities and triangle give the same equation.
>
> **⟨2⟩2.** Interchanging adjacent $Y$'s defines an action of $S_m$.
>
> **Proof.** The symmetry squares to one. Disjoint exchanges commute by
> interchange. On three factors, naturality of the symmetry moving one
> factor past the other two, applied to their own swap, gives the braid
> relation after expanding the block symmetries by the two hexagons.
> The adjacent relations suffice by the following elementary count.
>
> > **⟨3⟩1.** With generators $s_1,\ldots,s_{m-1}$ satisfying these
> > relations, every word is a word in $s_1,\ldots,s_{m-2}$ followed
> > by $r_j=s_{m-1}\cdots s_j$ for $1\le j<m$, or $r_m=1$.
> >
> > **Proof.** Right multiplication of $r_j$ by $s_i$ gives
> > $s_i r_j$ for $i<j-1$, $r_{j-1}$ for $i=j-1$, $r_{j+1}$ for
> > $i=j$ and $s_{i-1}r_j$ for $i>j$, within the available indices.
> > The last identity moves the final $s_i$ left by the commuting
> > relations, one braid, then commuting. Induct on word length.
> >
> > **⟨3⟩QED.** The abstract group has at most $m!$ elements by
> > induction from $m=1$. Adjacent transpositions sort any finite list
> > of distinct labels and realize $m!$ permutations. Thus the listed
> > relations present exactly $S_m$. The empty list has trivial action.
>
> **⟨2⟩3.** The resulting assignments respect tensor, symmetry and
> dagger.
>
> **Proof.** The merges of ⟨2⟩1 place disjoint permutations in their
> blocks. Each block exchange is the product of adjacent symmetries
> obtained by the hexagons. Adjacent symmetries are unitary and
> involutive, so inversion is the adjoint.
>
> **⟨2⟩QED.** There is a functor realizing $Y$. Any other such functor
> on the same $Y$ is identified with it by the iterated tensorators,
> since all permutation images are forced.

**⟨1⟩2.** The only extra datum for additive functors is $\varphi$.

**Proof.** Scalars in $\mathcal D$ commute because under unitors the
tensor of two unit endomorphisms equals their composite in either order
by interchange. Dagger supplies their involution. An additive dagger
functor gives the indicated homomorphism by conjugating with its unit
isomorphism. Conversely let $a\in R$ act on a tensor power by the
unitor conjugate of $\varphi(a)\otimes1$. This action commutes with
every arrow by naturality, is additive and respects product and dagger.
Apply it to each permutation coefficient and use biproduct injections
and projections to assemble the matrix. Matrix multiplication holds by
the injection identities, and distributivity of tensor gives the required
block permutations. The resulting tensorator is the direct sum of the
merges and the canonical distribution isomorphism. It is unitary since
the tensor products of the injections are pairwise orthogonal and sum
with their adjoints to the identity. All coherence identities may be
checked between summand injections and projections, where they reduce to
⟨1⟩1. Conversely those same blocks determine the functor.

**⟨1⟩3.** Transformations are exactly arrows $u:Y\to Y'$ on the indicated
component.

**Proof.** The unit component of a monoidal transformation is forced by
the two unitors of the functors. Naturality on unit scalars therefore
requires equality of the two maps $\varphi$. Tensor and sum inclusions
then force the component on a list to be the direct sum of $u^{\otimes m}$
in those coordinates. Every such $u$ works because identical arrows on
the factors intertwine the symmetries and scalars commute naturally.
Composition and identities are componentwise. The components are all
unitary exactly when the one at $X$ is. Omit the scalar and sum arguments
to obtain the first equivalence for $\mathsf B$.

**⟨1⟩4.** The statement extends to $\mathcal K_R$ with no new choices
up to a unique unitary fixing the original functor.

**Proof.** For each $p$ choose an isometry $s_p$ splitting $F(p)$.
Send an arrow $qfp$ to $s_q^\dagger F(qfp)s_p$. The identity and
composition follow by inserting $s_p s_p^\dagger=F(p)$. Two splittings
are related by the unique unitary $s'_p{}^\dagger s_p$ commuting with
the inclusions. Use this same formula for the tensor and sum comparison
of two splittings of the same projection, after applying the original
structural maps. Any two composites agree because they commute with the
same inclusions. A transformation $\alpha$ extends by
$s'_p{}^\dagger\alpha_A s_p$, forced by naturality on inclusion and
retraction. The corner identities prove functoriality and preservation
of the dagger.

**⟨1⟩5.** The scalar change laws hold on every arrow and sector.

**Proof.** A coefficient arrow $\theta:R\to S$ sends each coefficient
to its image and each projection to its entrywise image. Matrix
multiplication, tensor, sums and dagger commute with that operation.
For $\eta:S\to T$ the two successive applications are $\eta\theta$ in
each coordinate. The identity fixes every coordinate. Before or after a
target functor, each scalar has the same image by the target's unitor
and tensorator, and each summand permutation has the same image by
symmetry preservation. These comparisons determine their action on
transformations by ⟨1⟩3 and on splittings by ⟨1⟩4. On three successive
changes all parenthesizations have the same component on $X$ and unit,
so ⟨1⟩3–4 give the required coherence.

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish essential surjectivity and full
faithfulness, with the specified ambiguity. Step ⟨1⟩5 gives the
variance and coherence. In particular with $\mathcal D$ a matrix
category, a realization is specified by a coefficient homomorphism
and the chosen carrier. There is no preferred numerical dimension.

## Boundary and use

**Adapter.** In complex finite Hilbert spaces, (R) at the identity
coefficient arrow gives every finite carrier with all linear maps as
monoidal transformations. Restricting to isometric components gives
the isometric site by ⟨1⟩3. P05.3 identifies the resulting natural
amplitudes with $\mathcal A_{\mathbb C}$ after choosing finite control
bases. Under P05.7 v1, [discard](discard.md), 6cd81a7, ⟨1⟩1–4,
additional compatible discard data on one of its pure rows give exactly
the corresponding mixed realizations. A ring map alone does not provide
a positive trace rule.

**Failure test.** A transformation over distinct scalar maps would
give the same two maps on the unit by ⟨1⟩3. In particular complex
conjugation and identity cannot be identified when the imaginary unit
is marked. The composite $\mathbb N\to\mathbb Z\to\mathbb F_2$
sends $1+(12)$ on two wires to the same coefficient expression as the
direct parity map. Its value on the constant word is zero after either
route, while over $\mathbb N$ it has coefficient two.
