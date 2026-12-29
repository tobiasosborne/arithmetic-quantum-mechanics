# Can refinements and their arrows be reconstructed simultaneously?

**Proposed · P02.rings@1 · v1 · RingModel.quotients.** Keep two
equivalences distinct. An indexed diagram remembers its individual
resolutions. A pro-object permits common cofinal refinement and
eventual equality. Only the latter is classified by the topological
limit alone.

## Results and proofs

### P02.32 · Small indexed diagrams and simultaneous calibrations

**Inputs.** Any small index category with accepted finite devices at
the vertices, and candidate physical arrows on a generating graph,
with specified path equalities and, optionally, square-zero or nilpotent
quotient constraints. For a diagram over a relation presentation,
paths have finite length. At the physical level require each occurrence
of an identified port to use one frame. Take individual branches up to
phase with their nonnegative weights. When phases of separate paths
are controlled, include the specified circle variables and equalities
between their products. Arbitrary small systems use the axiom of
choice for well-ordering sets. All checks on an infinite system are
mathematical predicates.

**Output.** Equality of the decoded path maps, the required ideal
tests, and the P02.11 simultaneous witness test on **every finite
subsystem of constraints** are necessary and sufficient for an
actual compatible physical calibration. The full fibre is the closed
solution subset of the product of individual frame, lift and scalar
choices. The same test applies to existence of compatible lifts in
arbitrary systems of the finite thickenings of P02.30–31, including
compatibility of maps between such diagrams. At the arithmetic level
the P02.11 equivalence applies objectwise to all small diagrams,
natural transformations and their composition. It retains each chosen
index, each required equality and all automorphisms.

**Depends.** Local P02.11 at 0cfa29ae2bc6b47b0d5292ef0cb8222f98599954
for joint frames and scalar choices. P02.20 at
c08d73ea2e942625f2ebfb550dfa932355661df2 for ideal tests, P02.30–31
at 47903b696dd33f8eb6559ae3bfba6a99b2a14048 for finite lift choices.
A marked role or an equation on probabilities is retained, not
inferred from an equality of arithmetic maps.

**⟨1⟩1.** A family of finite-coordinate constraints on a product
of nonempty finite discrete sets has a simultaneous solution if every
finite subfamily does.

**Proof.** Well-order the coordinates. Assign values in that order,
requiring that all constraints together with the previously fixed
equalities remain finitely satisfiable. If every possible next value
failed, union the finitely many finite witnesses to failure, one
per possible value. This contradicts the preceding property. At a
limit ordinal every finite family of assignments was imposed at
an earlier stage. The resulting total assignment satisfies each
constraint since its finitely many coordinates are fixed. In particular
a product of finite sets is compact in the cylinder topology. Indeed
any closed subset is the intersection of the complements of the
basic cylinders disjoint from it, so the same argument gives the
finite-intersection property for arbitrary closed subsets.

**⟨1⟩2.** Circle choices with closed finite-coordinate constraints
obey the same principle.

**Proof.** Parametrize a circle by
$(b_n)_{n\ge1}\mapsto\exp(2\pi i\sum_n b_n 2^{-n})$ on binary
sequences. Nested dyadic intervals give a sequence for every angle
in $[0,1]$. The tail after $n$ has size at most $2^{-n}$, giving
continuity. Pull back every circle constraint to closed sets on
the product of the discrete coordinates and binary sequence spaces.
Apply ⟨1⟩1 and project a solution back. Nonuniqueness of a binary
expansion has no effect on existence.

**⟨1⟩3.** All needed conditions reduce to those in ⟨1⟩1–2.

**Proof.** Each vertex has the finite projective frame torsor of
P02.9, with a circle lift if requested. At a given pair of frames
the arrow scalar for a specified nonzero amplitude is unique by
P02.9 ⟨1⟩6. The unknown phase of a branch can instead be retained
as a circle. P02.11 tests each edge by exact matrix equalities,
and all path equalities use products of finitely many matrices or
scalars. These constraints are closed. The finite-thickening tests
in P02.31 give finite sets of algebraic lifts, with each compatibility
condition on finitely many variables. Empty choices are immediate
failures. Thus local satisfiability in the stated sense is sufficient
as well as necessary. The solution set and its compatible changes of
frames are obtained by these same equalities on all vertices.

**⟨1⟩4.** The arithmetic equivalence is preserved on indexed diagrams.

**Proof.** Apply P02.11 ⟨1⟩1 to each object and each generating edge.
The resulting maps agree on a relation precisely when their composites
agree, since the comparison sets are in bijection. Conversely use
the full device at each vertex and a common frame for every edge.
Natural transformations are exactly choices of the vertical maps
commuting with those horizontal edges. Testing them and composing
them objectwise preserves all squares, identities and inverses.
The inverse identifications of P02.11 are natural on every edge.
The weight and phase constraints in ⟨1⟩3 remain separate at the
physical level. In particular a commuting square of arithmetic
maps need not have equal unnormalized branch success on both paths.

**⟨1⟩QED.** The compactness argument of ⟨1⟩1–2 applied in ⟨1⟩3
gives the exact physical test. Step ⟨1⟩4 gives the more economical
arithmetic equivalence. The topology on the physical fibre is the
product of finite discrete and ordinary circle topologies.

### P02.33 · The pro-object, its topology and all continuous maps

**Inputs.** Small nonempty directed partially ordered index sets and
finite commutative unital ring systems
$(R_i,p_{ji}:R_j\to R_i)_{j\ge i}$ as in P02.32. The transitions may
be arbitrary, including the special cases of all surjections and of
all thickenings. The topology on finite stages is discrete.
Use the same foundational choice convention. Write
$R_\infty=\varprojlim_i R_i$ with subspace topology in the product.
Use a similar $S_\infty$. The pro-comparison set means
\[
             \varprojlim_j\varinjlim_i
                     \operatorname{Hom}_{\rm Ring}(R_i,S_j),      \tag{32}
\]
where the direct system precomposes along later indices. Equality
in a direct limit means agreement on a common later stage.

**Output.** The limit functor identifies (32) exactly with all continuous
unital maps $R_\infty\to S_\infty$. It is an equivalence with compact
Hausdorff topological commutative unital rings with a clopen basis.
Here clopen means open and closed. All isomorphisms are topological
ring isomorphisms. Every object admits an equivalent surjective system.
The original diagram need not be recovered from its limit at the
indexed level. Kernels of projections form a basis at zero. The
continuous characters of the additive limit are exactly the direct
limit of the finite character groups. Thickening systems with all
transitions surjective and nilpotent on kernels are characterized by
all reductions being isomorphisms along the transitions, among
surjective systems.

**Depends.** P02.32 ⟨1⟩1 for compactness and indexed recognition.
P02.20 ⟨1⟩1–5 at its pin for finite radicals and quotients. P02.2
at 158b5199d13f2b9d76ef59a0fb526a656c99122b for finite duality.

**⟨1⟩1.** The limit is a compact Hausdorff ring with the stated
neighbourhood basis. The image of its $i$th projection is
$C_i=\bigcap_{j\ge i}p_{ji}(R_j)$, attained by some later stage.

**Proof.** Compatibility is a closed set of coordinate equations,
so compactness follows from P02.32 ⟨1⟩1. Different tuples differ at
a discrete coordinate and ring operations are continuous coordinatewise.
A finite list of zero-coordinate conditions contains the kernel of
one common upper coordinate. To realize $x\in C_i$ in the limit,
impose the extra equation that the $i$th entry be $x$. Every finite
list of the equations is solved by a lift of $x$ to one common
upper stage and projection from it. Compactness gives a compatible
tuple. The reverse inclusion is forced by compatibility. The
intersection is attained since $R_i$ is finite. For each excluded
element find a later stage excluding it, then dominate that finite
list.

**⟨1⟩2.** Replacing $R_i$ by $C_i$ gives an equivalent surjective
system.

**Proof.** The image description in ⟨1⟩1 gives surjectivity of
$C_j\to C_i$. The inclusions give maps into the original stages.
For each $i$ choose a later stage whose projection lands in $C_i$
by ⟨1⟩1. Any two such projections agree at common later stages,
and likewise after any transition. Their composites with the
inclusions are the original transitions or their restrictions on
cores, which represent identities in (32).

**⟨1⟩3.** Formula (32) gives precisely the continuous maps.

**Proof.** First take one finite target $S_j$.

> **⟨2⟩1.** Any continuous map to this target factors through a
> finite stage.
>
> **Proof.** Its kernel is open, hence contains a projection kernel
> by ⟨1⟩1. This gives a well-defined ring map on $C_i$. Precompose
> with a later projection onto that image by ⟨1⟩1.
>
> **⟨2⟩2.** Two such maps agree on the limit exactly for eventual
> equality.
>
> **Proof.** Compare them at one common upper stage. Equality on
> the limit is equality on the image $C_k$ there. A further
> projection landing in $C_k$ gives actual equality. The converse
> is immediate by evaluation on compatible tuples.
>
> **⟨2⟩3.** A compatible family of these maps to $S_j$ is a unique
> continuous map into the limit.
>
> **Proof.** Take the tuple of their values. Compatibility gives
> the coordinate equations for $S_\infty$. The projection basis
> gives continuity and separation. Conversely projecting a continuous
> map gives exactly this family.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 give the claimed bijection. On two
> successive maps evaluate any final coordinate at a chosen finite
> intermediate stage and then at a realizing source stage. This is
> composition of representatives in (32), independent by ⟨2⟩2.
> Identities are the projection families.

**⟨1⟩4.** Every compact Hausdorff topological ring with a clopen
basis is recovered from its finite quotients.

**Proof.** We first produce enough open ideals.

> **⟨2⟩1.** A clopen neighbourhood $U$ of zero contains an open
> additive subgroup $H$.
>
> **Proof.** Compactness of $U$ and continuity of addition give
> one symmetric neighbourhood $V$ of zero with $U+V\subseteq U$.
> Indeed cover $U$ by finitely many neighbourhoods whose sums with
> corresponding zero neighbourhoods lie in $U$, and intersect the
> latter and their negatives. The additive stabilizer of $U$ contains
> $V$, so is open. It lies in $U$ since $0\in U$.
>
> **⟨2⟩2.** The ideal $I=\{x:Rx\subseteq H\}$ is open of finite
> index and lies in $U$, here writing $R$ for the topological ring.
>
> **Proof.** The subgroup property and ring multiplication give an
> ideal. It lies in $H$ by the unit. By continuity of multiplication
> at $(r,0)$ and compactness in $r$, the same finite-cover argument
> gives one neighbourhood of zero contained in $I$. Its open cosets
> cover the compact ring, so only finitely many occur.
>
> **⟨2⟩3.** The map to the limit over all such open ideals is a
> topological ring isomorphism.
>
> **Proof.** The ideals separate points and form a directed basis
> by intersections. Compatible cosets have the finite-intersection
> property and are closed because complementary cosets are open.
> Compactness gives an element realizing all cosets and separation
> gives uniqueness. Both directions are continuous by the same basis.
>
> **⟨2⟩QED.** The inverse is functorial since inverse images of open
> ideals under continuous maps are open ideals, giving exactly the
> representatives in ⟨1⟩3.

**⟨1⟩5.** The character assertion and the thickening criterion hold.

**Proof.** A continuous character on the compact additive group sends
a sufficiently small projection kernel into the arc of arguments
strictly between $-\pi/2$ and $\pi/2$. This arc contains no nontrivial
subgroup. For any nonzero angle in it, take the smallest positive
multiple of its absolute value reaching $\pi/2$, which is still
less than $\pi$. The kernel thus acts trivially, giving a character
on $C_i$. Use the attained image of ⟨1⟩1 to factor it at a later
stage. Equality is eventual by ⟨1⟩3 / ⟨2⟩2 applied to equality of
functions on that image. For a surjection of finite rings, nilpotent
kernel is equivalent to an isomorphism on reductions. Indeed if
the kernel is nilpotent then the preimage of a nilpotent is nilpotent
by taking the two powers in succession. Conversely an isomorphism
on reductions forces the kernel into the nilradical, nilpotent by
P02.20 ⟨1⟩1–2.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove the equivalence and all continuous
arrows. Step ⟨1⟩5 proves the dual and thickening statements. The
limit forgets a particular indexing, as even insertion of identity
stages gives the same topological object.

## Sources

The [proposal p. 10](../../../../proposal/programme/10.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 requests compatible local
towers. The compactness, factorization and inverse arguments above
are elementary derivations using the stated foundational choice
convention.

## Open scope

Finite satisfiability is a mathematical condition on the whole
diagram. The limit topology does not by itself supply a uniform bound
on how large an experiment is needed to detect a failed comparison.

## Diagnostics

Checking objectwise isomorphism classes alone discards the transition
arrows in (32). In the opposite direction an inverse system with
non-surjective transitions can contain elements that never lift to
a compatible tuple, which ⟨1⟩1 of P02.33 detects.
