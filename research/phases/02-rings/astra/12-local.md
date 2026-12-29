# Does the finite device recover the whole affine scheme?

**Proposed · P02.rings@1 · v1 · RingModel.charts.** Here a finite ring
is finite **as a set**. This includes every affine scheme finite over
a finite base ring and every affine scheme with finite coordinate ring.
Being finite over an arbitrary infinite base need not give a finite
register. That use of “finite” requires a separate adapter.

## Results and proofs

### P02.20 · Local factors, schemes, ideals and thickenings

**Inputs.** An intrinsic finite commutative unital ring $R$ of P02.5,
and similarly for other endpoints. Maps are the decoded unital arrows
of P02.9–11. Use the ordinary prime-ideal spectrum with its sheaf
defined by localization, and morphisms of locally ringed spaces.
Admit any finite base $B$ with decoded structure maps. A closed
thickening is represented on rings by a surjection with nilpotent
kernel. Its order can be specified by a bound on the vanishing power.

**Output.** One can recover, intrinsically and effectively:

* the canonical product of nonzero finite local factors $R_i$, with
  characteristic, units, maximal ideal, its powers, residue field and
  all idempotents, ideals, nilpotents and their products, sums,
  intersections, colon ideals and quotients,
* the entire finite affine scheme, including its structure sheaf, with
  all morphisms in geometric reverse direction, all finite-base
  changes, all closed subschemes, thickenings and sections,
* the canonical description of any map
  $f:\prod_{i\in I}R_i\to\prod_{j\in J} S_j$ by a function
  $\alpha:J\to I$ and local unital maps
  $f_j:R_{\alpha(j)}\to S_j$, with exact composition. Surjectivity
  holds exactly when $\alpha$ is injective and all $f_j$ are onto.
  The empty product is the zero ring and its spectrum is empty.

The affine comparison functor is contravariant from schemes to the
arithmetic category of P02.11. Its isomorphisms are the ring
isomorphisms with direction reversed. The physical matching groups
before the arithmetic quotient remain those of P02.6. Scheme points
over a finite test ring $C$ are the comparison arrows $R\to C$,
with the base diagram imposed when needed.

**Depends.** Local P02.5–6 at fa689bcf1f0a1b903d74fe410498bd27c5bab1d9
for the rings and their calibration groups. P02.9 at
5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2 and P02.11 at
0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 supply the equivalence on
maps with synchronized coordinates. The algebra and finite affine
anti-equivalence in this note are proved directly.

**⟨1⟩1.** A nonzero finite commutative ring without nontrivial
idempotents is local with nilpotent maximal ideal.

**Proof.** We verify the ideal assertion.

> **⟨2⟩1.** Every element has an idempotent positive power.
>
> **Proof.** Two positive powers agree. Past the smaller exponent
> the powers repeat with period their exponent difference. Choose
> an exponent past that point divisible by the period. Its double
> gives the same value.
>
> **⟨2⟩2.** In the given ring each nonunit is nilpotent and the
> nonunits form a proper ideal.
>
> **Proof.** An idempotent power from ⟨2⟩1 is either zero or one.
> The latter gives an inverse. Nilpotents are nonunits in a nonzero
> ring. Commutativity and the binomial expansion show the sum of
> elements killed by powers $a,b$ is killed by power $a+b$.
> Multiplication by any element preserves nilpotence.
>
> **⟨2⟩3.** This ideal is nilpotent and contains every proper ideal.
>
> **Proof.** No proper ideal contains a unit. List the finitely many
> nilpotents $x_j$ and exponents $b_j\ge1$ killing them. Every product
> of $1+\sum_j(b_j-1)$ elements of this list has a factor $x_j^{b_j}$.
> This proves ideal nilpotence.
>
> **⟨2⟩QED.** The nonunit ideal is the unique maximal ideal and the
> quotient is a field, since each element outside it is a unit.

**⟨1⟩2.** There is an intrinsic local product decomposition.

**Proof.** For any nontrivial idempotent $e$, the maps
$x\mapsto(ex,(1-e)x)$ and $(u,v)\mapsto u+v$ are inverse ring
isomorphisms onto the two factors with units $e,1-e$. Both have
smaller order. Iterate to reach the factors in ⟨1⟩1. There every
idempotent is $0$ or $1$, so in the product the minimal nonzero
idempotents under $a\le b$ if $ab=a$ are precisely the individual
factor units. They can be recovered as such in the original ring.
Their ideals $e_iR$ and the maps $x\mapsto e_i x$ are consequently
canonical without an order on the factors. For $R=0$ take no factors.

**⟨1⟩3.** Maps have the stated local description and surjectivity
test.

**Proof.** For each nonzero target factor, images of the source
idempotents are orthogonal idempotents summing to one. Exactly one
is one, since only zero and one are available. This determines
$\alpha(j)$ and the unital component map. A local component map
takes nilpotents to nilpotents and units to units by substitution,
so is local by ⟨1⟩1. Conversely such data define an arrow by coordinate
evaluation. Successive local descriptions compose by composing
functions toward the source and local maps toward the target.
Surjectivity implies componentwise surjectivity. Two targets sharing
a source cannot receive the pair $(1,0)$ from it, since the first
entry forces a unit and the second a nonunit. Conversely independent
sources and component surjectivity permit simultaneous lifting,
choosing arbitrary values for unused factors.

**⟨1⟩4.** This gives the full locally ringed space and its inverse
on maps.

**Proof.** We describe the sheaf, not just the residue fields.

> **⟨2⟩1.** The only prime ideal of a finite local factor is its
> maximal ideal. In the product the primes are exactly these points
> on the individual factors.
>
> **Proof.** Every prime contains each nilpotent by repeated primality.
> Apply ⟨1⟩1 and the field quotient. A prime quotient of a product is
> a nonzero domain. It has only the two trivial idempotents, so selects
> one factor exactly as in ⟨1⟩3.
>
> **⟨2⟩2.** Each point is open, its ring of sections is $R_i$ and
> the ring on any open subset is the indicated product with restriction
> by projection.
>
> **Proof.** The principal open $D(e_i)$ consists precisely of that
> point. Inverting $e_i$ forces $e_i=1$ and kills all other factors.
> Its universal localization is $R_i$. Disjoint union of these
> opens gives the product by the sheaf gluing and uniqueness laws.
>
> **⟨2⟩3.** Locally ringed maps are exactly the data of ⟨1⟩3.
>
> **Proof.** A continuous map on the finite discrete spaces is a
> function $\alpha$. A local map of stalks at each target-ring point
> defines the pullback on each open set by applying the specified
> component maps to pulled-back tuples. It respects restrictions,
> is forced by the singletons in ⟨2⟩2 and is local by ⟨1⟩3. The global
> sections map recovers precisely $f$. An empty source of geometric
> points gives the unique map from the empty scheme.
>
> **⟨2⟩QED.** The construction and global sections recover one
> another on objects and arrows. Composition and the two identities
> are coordinatewise as in ⟨1⟩3.

**⟨1⟩5.** The ideal and thickening tests are exact.

**Proof.** Enumerate additive subgroups and retain precisely those
stable under all scalar maps. They are exactly the ideals. For any
two, use generated sums of products for ideal product, set
intersection, subgroup sum and
$(I:J)=\{a:aJ\subseteq I\}$ for the colon. The quotient uses additive
cosets with multiplication of representatives, independent by the
ideal test. All are intrinsic since ring isomorphisms carry those
defining conditions. Characteristic is the additive order of $1$.
Closed subschemes have the quotient sheaves by ideals on each
singleton, hence globally by the product ideal of ⟨1⟩4. A
surjection with kernel $I$ is this quotient via the map from cosets.
It leaves the underlying points unchanged exactly when $I$ lies in
every prime, which by ⟨1⟩1,4 is equivalent to nilpotence of $I$.
Compute the least vanishing power or stop when a nonzero power
stabilizes, since ideal powers decrease. Compositions of nilpotent
quotients of exponents $a,b$ have exponent at most $ab$ because the
$b$th power of the composite kernel lies in the first kernel.
The image of an ideal in this paragraph under a general ring map
means the ideal generated by its images when extension of ideals
is intended.

**⟨1⟩6.** The finite affine equivalence respects base and points.

**Proof.** Requiring a fixed finite base $B$ is precisely requiring
the two maps out of $B$ to agree after the indicated substitution
by ⟨1⟩4. Thus a test point over $C$ is exactly a compatible map
$R\to C$. Fibre products over $B$ correspond to commutative
pushouts, which stay finite. Explicitly take the abelian group on
symbols $r\otimes s$ modulo additivity and $br\otimes s=r\otimes bs$.
Each generator is killed by the additive exponent of the finite
ring $R$ and there are finitely many, so the group is finite.
The product $(r\otimes s)(u\otimes v)=ru\otimes sv$ respects the
relations by distributivity and commutativity. Its unit is
$1\otimes1$. Compatible maps $u:R\to C$, $v:S\to C$ extend by
$r\otimes s\mapsto u(r)v(s)$, uniquely since each symbol is a
product of the two structure images. This proves the universal
property and checks arbitrary base change. A second base change
reassociates by the same universal property, sending every pure
tensor to the same tuple of factors. Every finite $B$-algebra is
finite as a $B$-module by taking all elements as generators, and a
finitely generated module over finite $B$ is finite as a set.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the canonical factors and arrows.
Steps ⟨1⟩4–6 identify sheaves, nilpotent structure, base change and
points. P02.11 transports these answers to the arithmetic category
with reversal on schemes and unchanged frame hypotheses.

## Sources

No scheme-theoretic reconstruction theorem is assumed. The terms prime
spectrum, localization sheaf, closed subscheme and locally ringed
morphism are used in their defining sense. The [proposal p. 2](../../../../proposal/programme/02.tex)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 motivates the variance.

## Open scope

Finite points over fields alone kill all nilpotents. Gluing schemes
outside this finite-cardinality affine domain and detecting them from
restricted probes are separate questions.

## Diagnostics

Repeated use of one source factor prevents surjectivity. Composing two
nilpotent quotients checks an exponent product and need not preserve
either smaller exponent. Both tests retain the full local ring at
each point.
