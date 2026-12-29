# What is the whole trace quotient for finite local observations?

**P01.14 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An explicit positive trace on the raw spans of
[P01.13](families.md#family-and-span-theorem). This is one specified
projection of `P01.duality@1`. Its relation to a graded numerical
trace is a separate question.

## Finite observations

**Definition.** Fix any small scheme $B$ and a set $\Lambda$ of
pairwise nonisomorphic tests $T=\operatorname{Spec}A\to B$, with $A$
a **nonzero finite local ring**. Allow all such tests up to isomorphism
when stated. A test and its base assignment are obtained within P01.3.
Write $X(T)=\operatorname{Hom}_B(T,X)$ for the compatible assignments,
and $G_T=\operatorname{Aut}_B(T)$. Require $X(T)$ finite at every
selected test, and impose the same condition on every witness. The
class is closed under fibre products by P01.13. Nonempty local tests
are connected, so evaluation of a finite disjoint union gives the
disjoint union of the evaluated sets.

Take finite complex linear combinations of isomorphism classes of
spans over $B$, additive under finite disjoint union of witnesses.
The empty witness is zero. Reverse the legs and conjugate coefficients
for the dagger. For a span $a=(X\xleftarrow{p}Z\xrightarrow{q}Y)$
the local history rule matches a witness at its two ends. Close a
loop by requiring identical final and initial labels and sum with
coefficient one per witness assignment. More explicitly use
$$
 K_T(a)_{y,x}=\#\{z\in Z(T): pz=x,\ qz=y\},\qquad
 t_X(a)_T=\sum_{x\in X(T)}K_T(a)_{x,x}
$$
for the open rule and, when $Y=X$, the closed rule. Extend linearly.
The independent inputs are the operational assignments and their
comparison graphs. The multiplicities here are outputs of the matching
rule. They are **unnormalized amplitudes** in this linearization, not
probabilities. The trace takes values in $\prod_{T\in\Lambda}\mathbb C$.

Use the trace radical
$$
 \mathcal I(X,Y)=
 \{a:X\to Y:\ t_X(ba)=0\text{ for every }b:Y\to X\}.
$$
Distinguish two arrow spaces. First take the literal quotient of finite
linear combinations. Then, where specified, complete it by compatible
restrictions to finite subsets of $\Lambda$, using the inverse limit
of the finite quotients. Agreement is exact on a finite set of tests.
No convergence of an infinite complex sum is used.

## Full trace and interpolation theorem

**Inputs.** All objects and witness spans as above, including the
closed subschemes of individual tests as available witnesses. Give
$\mathbb C[X(T)]$ the orthonormal basis of the assignments with the
action $g x=x\circ g^{-1}$.

**Output.** The radical is exactly the joint kernel of all $K_T$.
The completed arrow space is canonically
$$
 \prod_{T\in\Lambda}
 \operatorname{Hom}_{G_T}\big(\mathbb C[X(T)],\mathbb C[Y(T)]\big).
 \tag{20}
$$
For finite $\Lambda$ the literal quotient already has (20). Composition,
tensor, dagger and scalar traces are componentwise. Objects in the
completed quotient are isomorphic exactly when their fixed-point
counts at every test and every $g\in G_T$ agree. The same criterion
uses characters on the images for direct sums and projection sectors.
All these statements are stable under base change retaining the required
tests. Completion can add genuine inverses.

**Depends.** P01.13 v1 at `c899d88`, ⟨1⟩1–⟨1⟩5, for assignment
sets, spans, their compositions and base changes. External
[G0–G3](sources.md) at `4d0fa3d` for affine maps and quotients
of the finite test rings. Representation arguments below are given
directly over $\mathbb C$.

**⟨1⟩1.** Evaluation is a monoidal dagger representation at each test.

**Proof.** By P01.13 ⟨1⟩3–⟨1⟩4, evaluating a composed witness is taking
pairs of evaluated witnesses with the same middle assignment. Partition
the pairs by that assignment to obtain ordinary matrix multiplication.
The identity span gives the identity matrix and reversing the legs
transposes the matrix. Parallel composition over $B$ gives Cartesian
products of assignments, hence tensor products of matrices. Disjoint
union gives addition. Precomposition by $g^{-1}$ on witnesses is a
bijection of the corresponding fibres, proving $G_T$-equivariance.

**⟨1⟩2.** The radical is the joint kernel and quotienting respects
all the indicated operations and all further closing contexts.

**Proof.** If the matrices vanish, every translated composition,
tensor insertion and closing containing one instance of $a$ vanishes
by ⟨1⟩1. Conversely take $b=a^\dagger$. Then
$t_X(a^\dagger a)_T=\sum_{y,x}|K_T(a)_{y,x}|^2$. Vanishing at all
tests kills each matrix entry. Thus the ideal is two-sided, stable
under dagger and tensor, and every Gram matrix of such closed pairs
is componentwise positive semidefinite.

**⟨1⟩3.** A finite sum of spectra of quotient rings of $A$ as witnesses
isolates one orbit of entries at $T=\operatorname{Spec}A$ while
vanishing at every nonisomorphic test of no greater ring size.

**Proof.** Given $x\in X(T)$ and $y\in Y(T)$, use the finite signed sum
$$
 L_{x,y}=\sum_{S\subseteq A\setminus\{0\}}(-1)^{|S|}
       [X\xleftarrow{x i_S} T_S\xrightarrow{y i_S}Y],\qquad
 T_S=\operatorname{Spec}(A/(S)),\quad i_S:T_S\to T .
$$

> **⟨2⟩1.** Every $T_S$ is an admissible witness, and at any test
> $T'=\operatorname{Spec}A'$ the sum retains exactly the maps
> $u:T'\to T$ with injective ring map $A\to A'$.
>
> **Proof.** Between two finite affine rings there are finitely many
> functions, hence finitely many ring maps. A map over $B$ factors
> through $i_S$ uniquely iff the ring map kills $S$ by G3. The factor
> is automatically over $B$ by composition. The coefficient of this
> map in the sum is $(1-1)^{|\ker u^\#\setminus\{0\}|}$, interpreted
> as one for empty kernel away from zero.
>
> **⟨2⟩2.** If $|A'|\le|A|$, the retained maps are absent unless
> $T'\cong_B T$.
>
> **Proof.** An injection of finite sets with this size inequality
> is a bijection. The inverse of a bijective unital ring map is a
> unital ring map and the corresponding inverse respects $B$.
>
> **⟨2⟩3.** At $T$ the matrix is the orbit indicator of $(y,x)$
> times the cardinality of its stabilizer in $G_T$.
>
> **Proof.** The surviving maps are exactly the automorphisms by
> ⟨2⟩1–⟨2⟩2. The fibre of the orbit map at every attained pair
> is a coset of the stabilizer. Inversion permutes those automorphisms,
> so the orbit uses the action in the input convention.
>
> **⟨2⟩QED.** The stabilizer is finite and nonempty. Divide by its
> size for an exact orbit indicator, without changing the vanishing
> at the other tests specified in ⟨2⟩2.

**⟨1⟩4.** Formula (20) holds with the stated distinction concerning
completion.

**Proof.** On finite permutation bases an intertwiner is exactly a
matrix constant on simultaneous orbits of rows and columns. For a finite
set of tests, order them by nondecreasing ring size. At each test correct
the error of the current matrix by the orbit indicators of ⟨1⟩3.
This changes none of the earlier matrices, including tests at the same
size. There are finitely many corrections. Joint injectivity modulo
the radical follows from ⟨1⟩2. Taking compatible restrictions to all
finite sets gives precisely the product in (20). The representation
laws of ⟨1⟩1 persist at every finite restriction and hence in this
limit.

**⟨1⟩5.** The isomorphism criterion in (20) is equality of all the
stated characters.

**Proof.** Here are the finite-dimensional representation facts needed.

> **⟨2⟩1.** A finite group representation over $\mathbb C$ decomposes
> into irreducibles, and the endomorphism algebra of each irreducible
> is $\mathbb C$.
>
> **Proof.** Sum any positive inner product over the finite group to
> obtain an invariant one. Invariant subspaces have invariant orthogonal
> complements. Split until irreducible by induction on dimension.
> A nonzero map between irreducibles is invertible by its kernel and
> image. Subtract an eigenvalue from a commuting endomorphism to
> obtain a noninvertible map, necessarily zero.
>
> **⟨2⟩2.** For two representations $U,V$ with characters
> $\chi_U,\chi_V$ the dimension of their intertwiner space is
> $|G|^{-1}\sum_g\overline{\chi_U(g)}\chi_V(g)$.
>
> **Proof.** On the full matrix space average
> $a\mapsto g_V a g_U^{-1}$ over the group. This projects onto the
> invariant maps by translation of the summation index. Its trace
> is the dimension of its image. On matrix units the trace of the
> summand is $\operatorname{tr}(g_V)\operatorname{tr}(g_U^{-1})$,
> and the inverse trace is conjugate by the invariant inner product.
>
> **⟨2⟩QED.** Apply ⟨2⟩2 with irreducible $U$ and use ⟨2⟩1 to
> recover every multiplicity. Thus characters determine isomorphism
> and conversely. For a permutation matrix the trace is the number
> of fixed basis elements. In (20) the isomorphisms can be chosen
> independently. For a projection sector restrict to its invariant
> image, and extend an intertwiner back by inclusion and projection.
> This gives the same conclusion for sums and idempotent splittings.

**⟨1⟩6.** The trace quotient commutes with the indicated base changes.

**Proof.** Given $B'\to B$, take any selected $T'\to B'$ whose
composite to $B$ is in $\Lambda$ up to isomorphism. The universal
property of the product gives a bijection
$(X\times_B B')(T')=X(T')$ with the right side evaluated over $B$.
The same is true of $Z$ and of both witness maps. Hence the matrix of
the extended span is the same matrix after this identification.
The new automorphism group acts by restriction of the old one.
Any two identifications of the composite with a chosen representative
differ by an old automorphism, which preserves the intertwiner.
This proves descent of the kernel and defines the action on the
completed product. On two successive base changes both identifications
forget the two intermediate projections and retain the original one
to $X$, as in P01.13 ⟨1⟩3. This proves their coherence. If tests
outside the stated collection are added, the argument supplies no
such containment.

**⟨1⟩7.** Completion can add an inverse even for the unit object.

**Proof.** Work over $\operatorname{Spec}\mathbb Z$ with all finite
local tests. The span of the unit through $\mathbb A^1$ has scalar
$|A|$ at $\operatorname{Spec}A$ by the choice of one image for the
free generator. Its reciprocal exists in (20). Any literal finite
linear combination of spans has values in the additive subgroup
generated by its finitely many complex coefficients. If these
included all $2^{-m}$ for the tests $\mathbb Z/2^m$, choose a
$\mathbb Q$-linear functional on the finite rational span of the
coefficients and $1$, taking $1$ to $1$, by extending that one
element to a basis. The subgroup would map into rationals with
one bounded common denominator, while each $2^{-m}$ is unchanged.
This is impossible. Thus no literal inverse existed.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩4 determine precisely the trace radical
and every finite observation space. Steps ⟨1⟩5–⟨1⟩7 give the
completed object fibre, base change and the strictness of completion.

## Interpretation

**Adapter.** This rule sums over compatible witnesses of the raw
geometry. It is covariant on graph spans, with reversal represented
by adjoints. On the full class of finite local tests an extended base
test remains one of the old kind after forgetting its new base map.
On a subcollection this needs the qualification in ⟨1⟩6.

**Sources.** The direct interpolation argument uses only the listed
internal claims and [G0–G3](sources.md).

**Open.** The product description is for completed observations.
A prescription for a single finite experiment simultaneously realizing
an arbitrary infinite tuple would require a distinct uniformity theorem.
The weight rule is deliberately explicit and has no built-in claim to
numerical equivalence of algebraic cycles.
