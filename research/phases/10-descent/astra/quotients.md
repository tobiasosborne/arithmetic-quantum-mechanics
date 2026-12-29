# Can all scalar and solvable tests pass while a larger finite test fails?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
An arithmetic family with an exact answer, uniform over both kinds of
global field, arbitrary finite local actions and arbitrarily high
group-order cutoffs. The question here concerns a **specified adelic
family**, not emptiness of the entire rational set.

## Additional sources

- **G1.** The Stacks Project, [Lemma 66.14.2](https://stacks.math.columbia.edu/tag/07S7),
  HTML read locally on 2026-12-29,
  `e286074231f7f30a878ce7d84b8da83e77466858a63591a913865c7fda02bbeb`.
  For a free action of a finite locally free group scheme on a
  quasi-projective scheme the quotient sheaf is a scheme and the
  projection is a torsor.
- **G2.** The Stacks Project, [Lemma 35.14.4](https://stacks.math.columbia.edu/tag/02KM),
  same date, HTML
  `010dc4370e9613ef60253dc7d1cd6764c34f6e1814ba8c3c8ed8520ed37a4168`.
  Smoothness over the base descends through a surjective smooth
  morphism. Apply to a surjective finite étale morphism. For descent
  of a closed immersion use [E2](sections.md#source-and-input-dictionary),
  Theorem 4.3.7(ii) with Table 1, p. 302 / 316.
- **G3.** [Poonen Q](sources.md#q--arithmetic-points), same version
  and hash. Lemma 1.3.10 and Theorem 1.3.11, p. 10 / 24,
  identify a vector space with finite Galois semilinear action with
  the scalar extension of its invariant vector space. We use the
  honest linear action before projectivizing.

## P10.21 · The image for an arbitrary finite group

**Inputs.** An arbitrary global field $K$ and finite abstract group
$G$ viewed as a constant étale group, with no restriction on
$\operatorname{char}K$. Put
$$
 V=K[G]\oplus K[G],\qquad
 U=\mathbb P(V)-\bigcup_{g\ne1}\operatorname{Fix}(g),
 \qquad X=U/G .
$$
Use projective lines in $V$, right regular actions and the actual
scheme quotient. Let $r:U\to X$ be its projection. For $x_v\in X(K_v)$
write $c_v$ for the homomorphism $\Gamma_v\to G$ given by a chosen
element of the right fibre, up to conjugacy.

**Output.** $X$ is smooth, geometrically integral, separated and of
finite type over $K$, with a rational point. Every local or global
$G$-torsor occurs as a fibre. For the full adelic topology,
$$
 \overline{X(K)}
 = X(\mathbb A_K)^{\mathrm{et,Br}}
 = X(\mathbb A_K)^{\mathrm{et}}
 =\{x:\ \exists z\in\operatorname{Hom}_{\mathrm{cts}}(\Gamma,G)
       \ \forall v,\ \ c_v\sim_G z i_v\}.
$$
The global twists and all frame choices are those of P10.18. The
rational points themselves are the union of the images of the
rational points of the twists. The equality with closure need not
identify a fixed adele with a rational point.

**Dependencies.** G1–3, [P10.18](cover.md#p1018--single-cover-reduction)
at 5679894, ⟨1⟩1–4, [P10.19](lines.md#p1019--projective-complements-and-strong-approximation)
at 5b6fb55, all steps, and [P10.20](closure.md#p1020--local-finiteness-and-the-exact-closure-reduction)
at a7e4bf4, ⟨1⟩1–4, including [E1–2](sections.md#source-and-input-dictionary)
at b88d53f. All physical readings require the table access of P10.9
and P10.1 when used.

**⟨1⟩1.** The deleted geometric locus has support a finite union of
linear subspaces of codimension at least two.

**Proof.** For $g$ of order $d>1$ the action on the basis of $V$
is a union of $2|G|/d$ cycles of length $d$. A fixed projective line
is an eigenline. For each eigenvalue the coordinates on one cycle
are determined by its first coordinate, even in characteristic
dividing $d$. Thus the eigenspace has dimension at most $2|G|/d$,
of codimension at least $|G|\ge2$. There are finitely many
eigenvalues. The trivial group deletes nothing.

**⟨1⟩2.** The quotient and torsor have the asserted geometric
properties.

**Proof.** The stabilizer is trivial as a group scheme since $G$ is
constant and each nonidentity fixed locus has been removed. The
open $U$ is quasi-projective. Apply G1, converting a right action
to a left action by inversion. The torsor is finite étale by E2.

> **⟨2⟩1.** $X$ is smooth and of finite type.
>
> **Proof.** $U$ is smooth and $r$ surjective étale, so G2 gives
> smoothness. The image of the quasi-compact $U$ is quasi-compact,
> and smoothness includes local finite presentation.
>
> **⟨2⟩2.** $X$ is separated and geometrically integral.
>
> **Proof.** The preimage of its diagonal under $r\times r$ is
> the disjoint union of the action graphs in $U\times U$. Each
> graph is closed since $U$ is separated, and their disjoint
> finite union maps by a closed immersion. Descent along the finite
> étale surjection gives the closed diagonal by G2. Geometric
> irreducibility follows by surjectivity from the geometrically
> irreducible $U$ and geometric reducedness by ⟨2⟩1.
>
> **⟨2⟩QED.** The line of a single regular basis vector has
> trivial stabilizer and gives a rational point of $U$, hence of
> $X$. This and ⟨2⟩1–2 give the assertion.

**⟨1⟩3.** Over $F=K$ or $K_v$ every twist $U^z$ of this torsor is
an open of a split projective space of the same kind as $U$.

**Proof.** Choose a finite Galois layer through which $z$ factors.
Identifying an equivariant map from the twisting torsor by its value
at its marked element makes the twisted action
$u\mapsto\gamma(u) z(\gamma)^{-1}$. The same formula on vectors is
semilinear and composes according to the group law since it uses
a right action and the inverse of $z$. By G3 this descends to an
$F$-vector space of the original dimension. Projectivization gives
a split projective space. The open is stable under the twisted action
since freeness is preserved by $G$ and by field automorphisms.
In the descended coordinates its geometric complement has the same
linear components and codimensions as in ⟨1⟩1. Concretely, the
equivariant-bijection twist and this open have the same descent
isomorphisms on the finite splitting layer, so their defining maps
agree and descend by the sheaf property.

**⟨1⟩4.** Every local and global fibre class is attained, and
$U_{\bar K}$ is simply connected.

**Proof.** All these fields are infinite. P10.19, ⟨1⟩1 gives an
$F$-point on every twist by ⟨1⟩3, and its image realizes the
specified fibre class by E2, Theorem 8.4.1. This gives a construction
by choosing a vector in the descended space off the excluded locus.
Apply P10.19, ⟨1⟩3 to $U$ itself for simple connectedness.

**⟨1⟩5.** The closure equality holds.

**Proof.** The torsor in ⟨1⟩2 meets the geometric conditions of
P10.18 by ⟨1⟩4. Each twist in ⟨1⟩3 has constant Brauer group and
dense rational points in all its adeles by P10.19, ⟨1⟩2 and ⟨1⟩7.
P10.18, ⟨1⟩3–4 therefore identifies the last three sets in the
output with the union of images of the adelic twist spaces. Apply
P10.20, ⟨1⟩3–4 to this same torsor to identify that union with
the rational closure.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the realization and ⟨1⟩5 the
two-way comparison. A rational point lifts on its own fibre twist
by the identity, and every rational lift maps to a rational point,
which proves the stated formula before taking closures as well.

## P10.12 · No bounded or solvable family suffices

**Inputs.** Any global field $K$, any bound $b\ge1$, any finite
set $S$ of places, and any finite list of continuous homomorphisms
$h_v:\Gamma_v\to H_v$ to finite groups at those places, with at
least one nontrivial. Only these actual local actions are given.
One may take one quadratic action at any noncomplex place. Use
$H=\prod_{v\in S}H_v$ and embed it by P10.17 into $G$, keeping the
factor embeddings. Let $X$ be the resulting scheme of P10.21.

**Output.** There is an adele $x$ on $X$ realizing exactly these fibre
actions after inclusion and the trivial fibre at every other place.
All the following statements hold simultaneously.

- All Brauer classes on $X$ are constant. All scalar Brauer readings
  pass, also on the base changes of $X$ to finite extensions.
- Every finite étale torsor under a group of order at most $b$ or
  under a solvable group is pulled back from the field. Every finite
  tower built with such groups admits compatible lifts of $x$ passing
  all Brauer tests on its twists. This includes nonconstant coefficient
  groups of the indicated geometric orders or solvability.
- The single finite constant $G$-torsor rejects $x$. In particular
  $x\notin\overline{X(K)}$. One can require blindness also to all
  geometrically nontrivial permutation actions of degree at most
  any assigned $d$, by taking $b\ge d!$.

The assertion is about obstructions for a fixed family of local
preparations. The base has a rational point elsewhere. It separates
these tests by what they are allowed to inspect, even though a
linked tester ultimately reports a number.

**Dependencies.** P10.21 here, [P10.17](envelope.md#p1017--a-finite-enlargement-with-no-small-or-solvable-images)
at ddfa2d3, [P10.18](cover.md) at 5679894, ⟨1⟩1–6, [P10.19](lines.md)
at 5b6fb55, ⟨1⟩2–5, and [P10.8](density.md) at 2ea9ba4, ⟨1⟩1–3
including D1–3. The quadratic option follows from [P10.16](components.md)
at 2e392a0, ⟨1⟩1 by using a second noncomplex place.

**⟨1⟩1.** All the specified local actions are realized by one adele.

**Proof.** Use P10.21, ⟨1⟩3–4 on each indicated local cocycle.
At every other place take the same rational base point of P10.21,
⟨1⟩2 coming from a rational element upstairs. Its fibre is split.
Finitely many changes preserve the adelic tail.

**⟨1⟩2.** The scalar, solvable and bounded tests have the stated
blindness.

**Proof.** By P10.19 the total space has units $K^\times$, Picard
group $\mathbb Z$ and constant Brauer group. Each linear action
preserves the hyperplane class, so the Picard action is trivial.
Then $H^1(G,\mathbb Z)=\operatorname{Hom}(G,\mathbb Z)=0$.
P10.17 gives $H^2(G,K^\times)=0$ and exactly the required
exclusions on images. Apply P10.18, ⟨1⟩2 and ⟨1⟩5–6. Over a finite
field extension of $K$ the base change is still the torsor quotient
of the base-changed free open, with the same group, so the argument
applies again. Any geometric permutation action on at most $d$
letters factors through a subgroup of a symmetric group of order
at most $d!$. The geometric group is $G$ by P10.18, ⟨1⟩1, giving
the last exclusion.

**⟨1⟩3.** The union of conjugates of the local images outside $S$
is still dense in $\Gamma$.

**Proof.** In P10.8, ⟨1⟩2 the positive density in D1 is unaffected
by a finite exclusion. In its function-field step ⟨1⟩3 / ⟨2⟩2,
avoid the finitely many places of the auxiliary fixed field $W$
above $S$. There are finitely many by the finite extension in
that step and T1. A place centered on the chosen affine curve has
at most one centre there by separatedness. Remove the finitely
many such closed centres and take a nonempty affine open. D3 on
this fixed smaller model still gives a smooth point over arbitrarily
large extensions of degree coprime to $m$. Its place avoids $S$.
The rest of the decomposition argument is unchanged.

**⟨1⟩4.** No global homomorphism yields the local family.

**Proof.** A candidate $z$ has $z i_v=1$ for every $v\notin S$ by
⟨1⟩1. Its closed normal kernel contains the dense union from ⟨1⟩3,
so $z=1$. At an indicated place the nontrivial action remains
nontrivial under the injective embedding of P10.17. It cannot be
conjugate to identity.

**⟨1⟩QED.** Steps ⟨1⟩1–2 construct the family and certify all
the smaller tests. Steps ⟨1⟩3–4 and P10.21, ⟨1⟩5 give rejection
even from the closure.

## Diagnostics and limits

A local action can itself be noncommutative. For example one may take
any nonabelian finite quotient actually presented by the local data.
The claim does not require that every abstract finite group occur as
a local Galois group. The nonabelian resource detected by P10.12 is
the class of cover and the common frame, not a claim that arbitrary
classical postprocessing is weaker than a coherent circuit. The
marked finite actions can also be compared as classical tables.

The base in P10.21 is an open quotient. Replacing it by a smooth
proper compactification may introduce inertia at the boundary and
destroy the tested torsor. Such a replacement is not used.
