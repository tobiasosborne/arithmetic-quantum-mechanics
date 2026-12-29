# Does completion commute with every global field extension?

**P09.13 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An arithmetic adapter in P09.adelic@1. Uses
[P09.12](absolute.md#rational-places) at e941c55 for the rational
base, local extensions, absolute values and degrees. All places below
are classes of nontrivial absolute values as defined there. No
algebraic closure or separable parameter is supplied as a probe.

## Statement

**Inputs.** Any embedding $F\to E$ of global fields, i.e. finite
extensions of $\mathbb Q$ or $\mathbb F_p(t)$. Regard $F$ as a subfield
through the given arrow. For a place $v$ let $F_v$ denote its completion.
At a finite-residue place use the valuation ring $O_v$.
Write $\mathbb A_F$ for the restricted product of all completions
relative to these integer rings, with the full archimedean part.
A chosen basis of a finite-dimensional space gives the product topology
on its adelic scalar extension.

**Output.** The field extension is finite. Every place $u$ of $E$
restricts to a place $v$ of $F$, and each $v$ has finitely many,
at least one, extensions. There are canonical topological algebra
isomorphisms
$$
 F_v\otimes_F E\ \longrightarrow\ \prod_{u\mid v} E_u,\qquad
 \mathbb A_F\otimes_F E\ \longrightarrow\ \mathbb A_E .
$$
They send a pure tensor to the product of its two images at every
place. For **any** $F$-basis of $E$, its images form an $O_v$-basis
of $\prod_{u\mid v}O_u$ at all but finitely many $v$. All completions
are of the types in P09.12, global elements have finite support of
nonunit valuations when nonzero, and the maps commute with towers.
There is no separability condition. Only the separable extension
claim below asserts unramifiedness outside a finite set.

## Recognising factors as completions

**Inputs.** A finite extension $E/F$, a place $v$ with $F_v$ of one
of the types in P09.12, and a decomposition of $F_v\otimes_F E$
into a finite product of nonzero finite field extensions of $F_v$.

**Output.** The factors give exactly the places over $v$, and each
map $E\to E_u$ obtained by projection is the actual completion map.

**⟨1⟩1.** Each projection embeds $E$ densely in its factor and
induces a place over $v$.

**Proof.** A unital field map is injective. For a fixed $F$-basis
of $E$, finite lists of coefficients in $F$ are dense in the
corresponding $F_v$-coordinate space. Project continuously onto each
factor by finite-dimensional linear maps. The local topology is the
one given by the extending absolute value by P09.12, Complete
finite-residue extensions ⟨1⟩1–3 or Archimedean factors ⟨1⟩2–3.

**⟨1⟩2.** Any place $u$ over $v$ factors through one such projection.

**Proof.** The absolute value on $F$ induced from a representative
of $u$ is a positive power of a representative of $v$. These values
have the same Cauchy sequences and topology. Thus $F_v$ embeds
canonically into $E_u$ by limits. The maps of $F_v$ and $E$ extend
to a unital map from their tensor product. A partition of one by
orthogonal idempotents in a field has exactly one one. This selects
a single factor and the map on that field is injective.

**⟨1⟩3.** The selected factor maps isomorphically to $E_u$ with
its place topology.

**Proof.** If the base absolute value is raised to a power $\alpha>0$,
compare the induced absolute value on this factor with the $\alpha$-th
power of the local extending absolute value. Both are comparable by
fixed positive constants to the maximum basis norm raised to $\alpha$.
Indeed a basis gives an upper bound by the triangle inequality and
continuity, and the compact unit sphere gives the lower bound as in
P09.12, Complete finite-residue extensions ⟨1⟩2 / ⟨2⟩2. For the
real case use the same compact-sphere argument. Comparing powers of
each element gives equality. The image is complete and hence closed,
and contains dense $E$.

**⟨1⟩4.** Distinct factors cannot define equivalent places.

**Proof.** Otherwise there is a topological field identification of
the completions extending identity on $E$ by taking limits. It also
fixes $F_v$ by continuity. The two tensor projections would then
have the same kernel, contradicted by their coordinate idempotents.

**⟨1⟩QED.** The bijection and the claimed maps follow from ⟨1⟩1–4.

## The separable step

**Inputs.** Call a starting field $F$ admissible in this proof when
its completions are as above, it has at most finitely many
archimedean places and its nonzero elements have unit value at all
but finitely many finite places. Let $E=F[\alpha]$ with separable
monic minimal polynomial $g$ of degree $n$.

**Output.** Local splitting and the integral-basis assertion hold for
this step. $E$ is admissible and all but finitely many finite places
of $F$ are unramified in $E$. Each local algebra stays a product of
fields after any field extension of the local base.

**⟨1⟩1.** At every place $v$ the tensor product splits as required.

**Proof.** $F_v[X]/(g)$ is a product of fields by factorisation
and Bézout since $g,g'$ generate the unit ideal over $F$ and hence
over any extension field. The power basis identifies this quotient
with the tensor product. Apply Recognising factors as completions
and P09.12. This proof survives arbitrary further field extension
of $F_v$ because the same Bézout identity survives.

**⟨1⟩2.** Outside a finite set the order $B=O_v[\alpha]$ in this
product lies in $C=\prod_{u\mid v}O_u$ and $B/\pi_v B$ is reduced.

**Proof.** Exclude the archimedean places and denominators of the
coefficients of $g$ and of one Bézout identity for $g,g'$, finitely
many by admissibility. A root of the monic integral polynomial is
integral by the ultrametric inequality. The powers $1,\ldots,\alpha^{n-1}$
give a basis of $B$ by division and their independence over $F_v$.
The reduction is the quotient by $\bar g$ over the residue field,
a product of fields by the reduced Bézout identity.

**⟨1⟩3.** In ⟨1⟩2 one has $B=C$.

**Proof.** Both are compact open full lattices, by the basis just
given and P09.12, Complete finite-residue extensions ⟨1⟩4.
A sufficiently high power of $\pi_v$ takes $C$ into $B$ by uniform
contraction on a compact set.

> **⟨2⟩1.** If some $x\in C$ lies outside $B$, there is
> $y\in B\cap\pi_v C$ outside $\pi_v B$.
>
> **Proof.** Multiply $x$ by the least nonnegative power entering
> $B$. The power is positive and minimality gives the last exclusion.
>
> **⟨2⟩QED.** Then $y^m\in\pi_v^m C\subseteq\pi_v B$ for large
> $m$, contradicting reducedness in ⟨1⟩2.

**⟨1⟩4.** Each local ramification index in ⟨1⟩2 equals one.

**Proof.** Otherwise a local uniformiser in that component gives a
nonzero nilpotent modulo $\pi_v C$ by P09.12, Complete finite-residue
extensions ⟨1⟩3–5. Use ⟨1⟩2–3. The finite residue extensions are
separable since over a finite field each element is a root of a
polynomial $X^{q^m}-X$ with derivative $-1$.

**⟨1⟩5.** $E$ is admissible and any other global basis gives the
same integral assertion away from finitely many places.

**Proof.** Absolute values restrict nontrivially by P09.12,
Rational places ⟨1⟩5. There are finitely many factors over each
place by ⟨1⟩1. For a nonzero global element write it and its inverse
in the power basis and exclude the finitely many coefficient
denominators. Use ⟨1⟩2. For a new basis also exclude denominators
in the change matrix and its inverse. Then ⟨1⟩3 applies to the new
basis. Only factors over real or complex places can be archimedean.

**⟨1⟩QED.** The outputs follow by ⟨1⟩1–5. Along a tower of these
steps the bases multiply, idempotent products group the local factors,
and the finite bad sets project to finite sets. More explicitly
$(F_v\otimes_F E)\otimes_E L=F_v\otimes_F L$ via
$(a\otimes x)\otimes y\mapsto a\otimes xy$ for a next field $L$.
Tensoring a finite product distributes by its finitely many coordinate
projections and inclusions. Thus any finite list of separable
generators has the same conclusions. The generator polynomial over
each intermediate field divides a separable polynomial, so the step
applies.

## Finding a separating parameter

**Inputs.** A global function field $F$, finite over $\mathbb F_p(t)$
with no separability assumption, and $z\in F\setminus F^p$.

**Output.** Such $z$ exist. For every such $z$, $F$ is finite
separable over $\mathbb F_p(z)$, is admissible, and $z$ is not a
$p$-th power in **any** completion of $F$.

**⟨1⟩1.** $[F:F^p]=p$.

**Proof.** Frobenius identifies $[F^p:\mathbb F_p(t^p)]$ with
$[F:\mathbb F_p(t)]$. The degree of $t$ over the rational field
in $t^p$ is $p$ by grouping powers modulo $p$ after clearing
denominators. Compare the two tower degrees over $\mathbb F_p(t^p)$.

**⟨1⟩2.** $z$ is transcendental over $\mathbb F_p$ and
$F/k$ is finite for $k=\mathbb F_p(z)$.

**Proof.** A finite field is perfect since its injective Frobenius
is surjective. Thus $z$ cannot be algebraic over $\mathbb F_p$.
Clear denominators in a polynomial relation for $z$ over
$\mathbb F_p(t)$ to obtain a nonzero polynomial in $t$ over $k$,
nonzero by transcendence of $z$. This makes $t$ algebraic over $k$.
The field $F$ is generated over $k$ by $t$ and finitely many elements
algebraic over $\mathbb F_p(t)$.

**⟨1⟩3.** For any field $H$ of characteristic $p$, $z\in H\setminus H^p$
and $a\ge1$, the polynomial $X^{p^a}-z$ is irreducible over $H$.

**Proof.** In a field containing a root $\beta$ it is
$(X-\beta)^{p^a}$ by the binomial identity. Such a field exists by
adjoining a root of an irreducible factor. Any proper monic nonconstant
factor would be $(X-\beta)^d$ for $0<d<p^a$. Write $d=p^r m$ with
$p\nmid m$. Its coefficient of $X^{d-p^r}$ is $-m\beta^{p^r}$,
so $\beta^{p^r}\in H$. As $r<a$ this would give $z\in H^p$.

**⟨1⟩4.** Every element of $F$ is separable over $k$.

**Proof.** Let $k'=\mathbb F_p(z^{1/p})$. By ⟨1⟩3,
$F\otimes_k k'=F[X]/(X^p-z)$ is a field. If some element had an
inseparable minimal polynomial $g$ over $k$, irreducibility would
force $g'=0$. Thus $g$ is a nonconstant $p$-th power over $k'$,
since all coefficients in $k$ have $p$-th roots there.
The quotient $k'[X]/(g)$ would have a nonzero nilpotent. It embeds
in the displayed field by extending a $k$-basis of the simple
subextension to a basis of $F$, a contradiction.

**⟨1⟩5.** The rational base is admissible, and $F$ is admissible.

**Proof.** P09.12, Rational places, gives all completions of $k$.
Factoring numerator and denominator gives finite support. Apply the
separable step and its tower conclusion to ⟨1⟩2 and ⟨1⟩4.

**⟨1⟩6.** The parameter $z$ remains outside $F_v^p$ at each place
$v$ of $F$.

**Proof.** First take the underlying rational place $w$ of $k$.
At infinity $z$ has valuation $-1$. At a finite prime $P$, if
$z=y^p$ then $P(z)=P(y)^p$ would have valuation divisible by $p$,
whereas $P(z)$ is a uniformiser. Thus $k_w[X]/(X^p-z)$ is a field
by ⟨1⟩3. Base change the separable tower of ⟨1⟩5 from $k_w$ to
this field. Its result is a product of fields by the separable
step ⟨1⟩1 applied successively, hence reduced. The component
$F_v[X]/(X^p-z)$ could not be reduced if $z\in F_v^p$.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give existence, separability, admissibility
and uniform persistence at every completion.

## The purely inseparable step

**Inputs.** Let $F$ be a global function field,
$z\in F\setminus F^p$, $q=p^a>1$, $E=F[y]$, $y^q=z$.

**Output.** For each $v$ of $F$ there is exactly one $u$ above it.
The local tensor is a field of degree $q$ and the powers
$1,y,\ldots,y^{q-1}$ form an integral basis at all but finitely many
$v$. Every local extension has ramification index $q$ and residue
degree one.

**⟨1⟩1.** The tensor $F_v\otimes_F E=F_v[Y]/(Y^q-z)$ is a field
of degree $q$.

**Proof.** Apply Finding a separating parameter ⟨1⟩3 and ⟨1⟩6
to the global and local polynomials. Use Recognising factors as
completions to identify the unique completion.

**⟨1⟩2.** Its residue extension is trivial and $e=q$.

**Proof.** Every element of the field in ⟨1⟩1 has $q$-th power
in $F_v$, by the power basis and Frobenius. Integral elements give
residues whose $q$-th powers belong to the base residue field.
Frobenius is bijective there and injective on the extension field.
Thus all residues are in the base. Use P09.12, Complete finite-residue
extensions ⟨1⟩5.

**⟨1⟩3.** At all but finitely many $v$ there is a uniformiser of
$E_u$ in $O_v[y]$ and $y$ is integral.

**Proof.** Apply Finding a separating parameter to $z$. Exclude the
places over the pole and over the finitely many places of ramification
for the separable extension $F/\mathbb F_p(z)$, using The separable
step ⟨1⟩4 and the tower rule. For each remaining $v$ let $P$ denote
the underlying monic irreducible of $\mathbb F_p[z]$.
Then $v(P(z))=1$, and $y$ is integral because $z$ is. The identity
$P(y)^q=P(z)$ and ⟨1⟩2 give $v_u(P(y))=1$.

**⟨1⟩4.** At these places $O_v[y]=O_u$.

**Proof.** This subring is compact as a sum of the $q$ compact
multiples of $O_v$ from the power basis, hence is closed.
By ⟨1⟩2 it contains lifts of every residue, and by ⟨1⟩3 a
uniformiser. Iteratively subtract a residue lift and divide the
remainder in $O_u$ by that uniformiser. The partial digit sums
converge to each element of $O_u$ and belong to the closed subring.

**⟨1⟩QED.** The powers are independent by ⟨1⟩1 and span by ⟨1⟩4.
Steps ⟨1⟩1–2 hold even where the power basis is not integral.

## All arrows and the adèle topology

**Inputs.** Those of the statement.

**Output.** The claimed local and restricted product maps, independent
of all choices, with their unit and tower laws.

**⟨1⟩1.** All global fields are admissible and every embedding here
is finite.

**Proof.** The characteristic is common. For number fields start
with the rational list in P09.12 and use The separable step, since
a nonconstant irreducible polynomial in characteristic zero has
nonzero derivative coprime to it. The degree bound comes from
finiteness over $\mathbb Q$. In positive characteristic use Finding
a separating parameter ⟨1⟩1–5 for admissibility. Any transcendental
element of the smaller field gives a rational subfield over which
the larger one is finite by the argument of its ⟨1⟩2, using only
transcendence in that argument.

**⟨1⟩2.** Every such extension is a tower of the steps just proved.

**Proof.** Adjoin finitely many generators, for instance a basis.
For a minimal polynomial in positive characteristic write
$g(X^{p^a})$ with $a$ maximal, so that $g$ is irreducible with
nonzero derivative. For a root $y$ first adjoin $z=y^{p^a}$,
which is separable. The remaining degree is $p^a$ by the degree
of the original polynomial. If $a>0$, $z$ cannot be a $p$-th
power in this intermediate field, by that degree. Apply the purely
inseparable step. Each intermediate field is global by finiteness.
In characteristic zero the separable steps suffice.

**⟨1⟩3.** For every $v$ the canonical map
$F_v\otimes_F E\to\prod_{u\mid v}E_u$ is a topological algebra
isomorphism, with $\sum_{u\mid v}[E_u:F_v]=[E:F]$.

**Proof.** Use ⟨1⟩2, the two local identifications, and the explicit
tower reassociation of The separable step ⟨1⟩QED. Each resulting
place has a unique restriction at each preceding step by the
definition of restriction. All spaces are finite-dimensional with
the basis topology, so each invertible linear identification is a
homeomorphism. Compare dimensions over $F_v$.

**⟨1⟩4.** Any prescribed global basis gives the full integral
lattice at almost all $v$.

**Proof.** For bases from ⟨1⟩2 use products of the step bases.
Outside the projected finite exceptional sets the coordinates in
the last basis are integral at every intermediate place. Expanding
each coordinate in the preceding integral bases gives exactly the
product basis with integral coefficients. Iterate through the tower.
For a different basis exclude the finitely many further denominators
of both change matrices by admissibility in ⟨1⟩1.

**⟨1⟩5.** The adelic map is well defined and is a topological ring
isomorphism.

**Proof.** In one finite basis the source is $[E:F]$ copies of
$\mathbb A_F$. By ⟨1⟩3–4 its local maps and inverses preserve all
but finitely many full integral subgroups. The finite restricted
condition and open product charts therefore correspond both ways.
The map on each pure tensor is the specified product of images, so
addition, multiplication and the unit are preserved. Global basis
changes and their inverses are continuous by ⟨1⟩4.

**⟨1⟩6.** The result is independent of the tower and associative for
successive embeddings $F\to E\to L$.

**Proof.** In every factor both routes send a pure tensor
$(a\otimes x)\otimes y$ to the product of the three images in
$L_w$ at the place $w$ in question. These span the source. The maps
of completions are forced by continuity on dense subfields by
Recognising factors as completions. A further step multiplies a fourth
image irrespective of the reassociation, and the identity field map
gives ordinary scalar multiplication.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give the statement with no excluded
ramified or inseparable places.

## Failure test

In the purely inseparable step a repeated polynomial over a local
base would leave a nilpotent in the tensor product. Finding a
separating parameter ⟨1⟩6 is precisely what rules this out for a
global function field. Conversely a purely inseparable extension of
degree greater than one is ramified at **every** place by the purely
inseparable step ⟨1⟩2. The finite set exceptional for an integral
basis must not be used as a ramification list.
