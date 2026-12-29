# Can the resolution directions find their own local factors?

**Proposed · P02.rings@1 · v1 · RingModel.quotients.** The object in
this note is the compact ring built from finite readings. It need not
come with a set of places. A local field is obtained only after further
tests. No global diagonal, global field or archimedean place is implied.

## Results and proofs

### P02.34 · Intrinsic product of profinite local rings

**Inputs.** Any system of P02.33. Use its surjective core and limit
$O$. Allow arbitrary continuous unital ring maps between such limits.

**Output.** The minimal nonzero idempotents $e_v$ of $O$ index its
canonical product
\[
                            O\simeq\prod_v O_v,\qquad O_v=e_v O.
\]
Every factor is a nonzero compact local ring with finite residue field
and a clopen basis. It is the limit of one directed family of finite
local thickenings. Conversely all such products occur. A continuous
unital map to another such product is exactly a function from target
indices to source indices and a continuous local ring map from the
selected source factor to each target factor. The decomposition is
natural with this variance. The zero ring has no indices. In an
all-thickening system the set of factors and their residue fields
are already stable at every stage.

**Depends.** Local P02.20 ⟨1⟩1–3 at
c08d73ea2e942625f2ebfb550dfa932355661df2 for finite factors and the
surjection test, and P02.33 at 91c8166f1cb317f7648d31e51e871a2792fa69bd
for limits, stabilization of images, finite quotients and reductions.

**⟨1⟩1.** The factor indices of the surjective system form an
increasing directed union, with a surjective system of local rings
over each surviving index.

**Proof.** By P02.20 ⟨1⟩3 every transition from a later stage chooses
a distinct later factor for each earlier one and a surjection on that
factor. The index injections compose by that same step. Identify two
indices when their later images agree. Directedness and injectivity
make this an equivalence with every finite index set embedded in
the union. Stages containing a given index form a cofinal directed
set. The local component maps on these stages are onto. Their
residue-field maps are surjective unital field maps and hence
isomorphisms. Their kernels lie in the nilpotent maximal ideals, so
these are thickenings.

**⟨1⟩2.** The local limit $O_v$ is a compact local ring with the
stated residue field.

**Proof.** P02.33 gives compactness and surjectivity of projections.
The compatible residues define one map to the finite residue field.
An element with nonzero residue has a unit at every coordinate,
with compatible inverses by uniqueness of inverses. A zero-residue
element cannot be a unit. Thus the residue kernel is exactly the
ideal of nonunits, giving locality.

**⟨1⟩3.** The product decomposition is intrinsic and exhaustive.

**Proof.** A compatible tuple of finite product elements supplies
one compatible local tuple per index and conversely. These maps are
inverse ring homomorphisms and continuous since every finite coordinate
uses finitely many local coordinates and vice versa. In a local ring
an idempotent $e$ or $1-e$ must be a unit, so $e=1$ or $0$.
Consequently idempotents of the product are exactly characteristic
functions of subsets of the indices. Its minimal nonzero idempotents
are the singletons. This identifies the coordinate construction
with $e_v O$ canonically. Conversely a compact Hausdorff local ring
with a clopen basis has finite quotient presentation by P02.33.
Every nonzero quotient by an open proper ideal is local since units
remain units and the quotient of the unique maximal ideal is maximal.
Products are obtained by taking finite subproducts of such quotients.
If the original system only has thickenings, its maps induce
isomorphisms of all reductions by P02.33 ⟨1⟩5, so no indices
are added or lost.

**⟨1⟩4.** Continuous maps have precisely the stated component form.

**Proof.** Project to one nonzero local target and then to its
finite residue field. By P02.33 ⟨1⟩3 this composite factors through
a finite source stage, so selects one index $v$ by P02.20. The image
of $e_v$ in the actual target factor is idempotent with residue one,
hence one. Thus the full map on this target factors through $e_vO$.
The resulting map is continuous. Its residue composite factors
through a finite local quotient and is local by P02.20, so it
takes nonunits into the maximal ideal. Conversely all families of
such maps are continuous in the product topology, with the index
and component composition of P02.20 ⟨1⟩3. This also handles the
empty target and excludes a map from zero into a nonzero target.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the presentation, converse,
intrinsic indices, and all continuous arrows.

### P02.35 · Exact discrete valuation tower test

**Inputs.** A nonzero local factor $O$ as above. Write $\mathfrak m$
for its residue kernel, $k=O/\mathfrak m$ and $q=|k|$. Use one
of the following equivalent finite-stage conditions.

1. In a cofinal surjective local presentation, every nonzero stage
   has principal maximal ideal and the nilpotence lengths are unbounded.
   The length of a field is one.
2. The system admits a cofinal model with a stage $R_n$ for every
   $n\ge1$, residue $k$, principal maximal ideal $\mathfrak m_n$ of
   least vanishing exponent $n$, and transitions onto $R_j$ with
   kernel $\mathfrak m_n^j$ for $n\ge j$.

An intrinsic test is to take all nonzero finite continuous quotients
and use condition 1. Completeness below refers to the valuation topology.

**Output.** These conditions hold exactly when $O$ is a complete,
nonfield discrete valuation ring with finite residue field, with that
topology. Its powers give the canonical system
$R_n=O/\mathfrak m^n$, of order $q^n$, and its fraction field $K$ is
locally compact with normalized value $|x|=q^{-v(x)}$. No uniformizer
is marked. The construction recovers residue characteristic $p$, residue
degree $f$, equal versus mixed characteristic, the absolute ramification
index $e=v(p)$ in the mixed case, and the valuation and residue changes
along continuous local maps. A continuous local unital arrow between
such rings either factors through the residue field or is an embedding
with positive integral valuation scale, extending uniquely to a continuous
field embedding. The arrows coming from such embeddings are exactly
the injective local arrows here. In this statement, field embeddings
are required to respect the displayed valuation rings and their
maximal ideals.

**Depends.** P02.34 above for the local presentations and P02.33
at its pin for compactness and images. No classification of local
fields is used.

**⟨1⟩1.** In a nonzero finite local stage with maximal ideal $(t)$
of least vanishing exponent $n$, the ideals are exactly $(t^j)$,
$0\le j\le n$, and the order is $q^n$.

**Proof.** A nonzero element belongs to a last nonzero layer,
so is $t^j u$ with $u$ a unit, since a nonunit coefficient puts
it in the next layer. An ideal containing an element of least
such $j$ is precisely $(t^j)$. The map
$k\to(t^j)/(t^{j+1})$ sending a residue to its lift times $t^j$
is well defined and onto. Its kernel is zero since otherwise a
unit coefficient would give $t^j=t^{j+1}b$, hence
$t^j(1-tb)=0$ with $1-tb$ a unit. Thus each layer has order $q$.
Use $t=0$ in length one.

**⟨1⟩2.** Condition 1 gives condition 2 and a compatible
uniformizer in $O$.

**Proof.** A transition between the indicated stages preserves
residue fields and by ⟨1⟩1 its kernel is the power indexed by
the target length. For any requested length $n$, take a higher
stage and quotient by its $n$th maximal-ideal power. The results
from different choices are canonically identified by passing to
a common later stage, since all the kernels there are the same
power. The identifications satisfy the triple equality by
surjectivity. This gives the model of condition 2 and the same
limit since every original finite stage appears at its own length.
The converse is immediate. In this model pick a nonzero maximal
ideal element in $R_2$ and lift it to $\pi\in O$ using P02.33.
Its image in every higher stage has degree one in the filtration,
hence generates the maximal ideal by ⟨1⟩1.

**⟨1⟩3.** The kernel of the projection to $R_j$ is
$\pi^j O=\mathfrak m^j$ and every nonzero element is uniquely
of the form $\pi^j u$ in valuation and unit for this $\pi$.

**Proof.** We justify the simultaneous lifting and absence of zero
divisors.

> **⟨2⟩1.** An element projecting to zero in $R_j$ is a multiple of
> $\pi^j$ in $O$.
>
> **Proof.** At every later stage the equation $\pi^j y=x$ has a
> solution by ⟨1⟩2. The corresponding closed conditions on $y\in O$
> are finitely satisfiable by lifting a solution at one common upper
> stage. Compactness supplies a simultaneous solution. The reverse
> inclusion follows at the $j$th stage itself. For $j=1$ this gives
> $\mathfrak m=\pi O$.
>
> **⟨2⟩2.** A nonzero $x$ has a finite last layer $j$ and a unit
> coefficient.
>
> **Proof.** The kernels intersect in zero and an element outside
> $\mathfrak m$ is a unit. After the division in ⟨2⟩1 the coefficient
> cannot lie in $\mathfrak m$, since that would put $x$ in the next
> layer.
>
> **⟨2⟩3.** The order of a product of nonzero elements is the sum
> of their orders and the product is nonzero.
>
> **Proof.** Their unit coefficients multiply to a unit. The power
> $\pi^{j+k}$ survives at stage $j+k+1$ by ⟨1⟩1–2 and generates
> that last nonzero layer. It cannot fall into a higher layer after
> multiplication by a unit.
>
> **⟨2⟩QED.** The product property gives cancellation of $\pi^j$,
> hence uniqueness of the coefficient once $\pi$ is fixed.
> The layer number uses only the ideal filtration.

**⟨1⟩4.** The asserted valuation ring, field and converse follow.

**Proof.** Every nonzero ideal is a power by choosing its least
layer as in ⟨1⟩1. By ⟨1⟩3 the domain has valuation $v$ extending
to $v(x/y)=v(x)-v(y)$, independent of presentation. Sums have
order at least the minimum by ideal containment. The elements
of the fraction field of nonnegative order are exactly $O$.
A Cauchy sequence in $O$ has an eventual value at every finite
stage and these values are compatible, giving its limit. A field
Cauchy sequence has a tail in a translate of $O$ and so converges.
The open ball subgroup $O$ is compact by P02.33. Multiplication by
$\pi$ scales its coset-counting volume by $1/q$ since the first
quotient has $q$ elements. This gives the stated absolute value.
Conversely a complete discrete valuation ring with finite residue
field has principal powers with the layers of ⟨1⟩1, and its map
to the limit of these quotients is injective by finite order of
nonzero elements and onto by taking a Cauchy sequence of compatible
lifts. Its topology is that limit topology. Every proper open
ideal is one of the powers.

**⟨1⟩5.** The characteristic, ramification and arrows are intrinsic.

**Proof.** The finite residue field has prime characteristic $p$,
since the least positive multiple killing its unit is prime by the
absence of zero divisors. Its dimension as a vector space over
$\mathbb F_p$ gives $f$ and $q=p^f$. The domain has either this
characteristic or characteristic zero. Compute whether $p\cdot1$
is identically zero at every level, and otherwise its last zero
projection gives $e=v(p)$. A local map $h$ takes units to units,
and sends a uniformizer either to zero, killing the maximal ideal
and factoring through $k$, or to an element of strictly positive
finite order $a$. By ⟨1⟩3 in the latter case
$v'(h x)=a v(x)$ on nonzero elements. Thus it is injective and
extends by fractions uniquely, continuously by this formula.
Conversely a field embedding preserving the indicated rings and
maximal ideals restricts to such a local injection. The residue
map is the induced field inclusion. Under a composite the positive
scales multiply by substitution, and the induced residue embeddings
compose. In particular a map to stage $n$ factors through source
stage $\lceil n/a\rceil$ in the injective case.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the finite tests, inverse,
topology and comparison statements. The universal vanishing test
for equal characteristic is an infinite condition.

## Sources

The [proposal p. 10](../../../../proposal/programme/10.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 requests detection of
residue fields, topology and ramification. The proofs use the local
algebra of P02.20 and the inverse systems of P02.33. No local or
global field structure theorem is imported.

## Open scope

The compact product alone does not choose a diagonal arithmetic lattice.
It also cannot choose archimedean components. Those are extra inputs
to P09. Absolute ramification and the filtration of a supplied Galois
action are different data.

## Diagnostics

Bounded lengths give a finite ring, excluded from the nonfield
discrete valuation conclusion. A nilpotent maximal ideal alone does
not force the principal-ideal test. Two independent square-zero
directions in the maximal ideal cannot be generated by one element
over the residue field.
