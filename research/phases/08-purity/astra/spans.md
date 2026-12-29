# Can a single gluing rule generate all curve arrows?

## P08.7 · Finite spans with scheme lengths · v1 · Proposed

Astra, 2026-12-29. A presentation of the correspondence inputs to
P08.product@1, called **P08.span@1**. The generating operation joins
two finite records by equality at the middle curve, retaining the whole
tensor product of their algebras.

**Inputs.** All curves are smooth projective geometrically connected over
a common finite field. Admit all finite locally free spans
$C\xleftarrow{l}X\xrightarrow{r}D$, with no smoothness or reducedness
requirement on $X$. A span is described by finite algebra presentations
on affine charts over each end, with multiplication, overlaps and
structure maps agreeing. Use a promise of compatibility and finite local
freeness, with charts of freeness allowed. The comparison alphabet contains
ordinary polynomial relations and gluing, not a primitive operator for
each map of Jacobians. Use finite linear combinations of span symbols.
Composition uses fibre product and extends bilinearly. Dagger reverses a
span and conjugates coefficients. The diagonal span is the identity.
Allow all finite extensions as stages for geometric labels.

**Output.** Each span gives a line $\lambda_X$ on $C\times D$ with
effective Cartier cycle $(l,r)_*[X]_1$, including generic multiplicities.
This supplies the label for P08.3. All geometric correspondence fillings
are generated modulo its nulls. The same holds for labels defined over
each finite ground field. The composition rule works before taking
nulls. Its descent and trace are the next claim.

**Equivalence and cost.** Isomorphic spans give the same line class.
Disjoint unions add. Reflection uses the flip and scalar extension pulls
back the label. This deliberately forgets span data invisible to the
cut. The image statement is mathematical. Evaluation is effective from
finite presentations as specified below. There is no cost bound for
listing enough generators of the entire quotient.

**Dependencies.** P08.3 at `9e7a182`
[projection and presentations](surface.md#construction-and-proof)
and P08.4 at `deb62a8` [kernel algorithm](compiler.md#proof).
External [C2–3, M1, CH1](sources.md#finite-span-gluing), V3–4 in
[coherent geometry](sources.md#coherent-geometry).

### Proof

**⟨1⟩1.** The raw operations preserve the input type and obey the
claimed identity, composition, dagger and extension rules up to canonical
span isomorphisms.

**Proof.** A base change of a finite locally free algebra is finite
locally free of the same rank, by tensoring a local basis. A composite
is finite flat by composition of exact tensor functors, hence locally
free by M1. Over a connected end the ranks multiply, as is seen on
fibres by freeness over each local factor of the intermediate finite
algebra. Apply this to both legs of a fibre product. Reversal exchanges
the two orders. The associator, unit, reversal and base-change
isomorphisms all match the same tuples of compatible test-scheme points.
This proves their coherence even for nonreduced middle records.

**⟨1⟩2.** For $h=(l,r):X\to S=C\times D$ the zeroth Fitting ideal
of $M=h_*\mathcal O_X$ is an invertible ideal defining an effective
Cartier divisor $Z_X$.

**Proof.** The map factors as the graph of $r$ in $X\times D$
followed by $l\times1$, hence is finite. We include the local argument
for the ideal.

> **⟨2⟩1.** For a presentation with $b$ generators take the ideal of
> all $b$-rowed maximal minors of the relation matrix, with unit
> ideal when $b=0$. This commutes with localization, scalar extension
> and changes of presentation.
>
> **Proof.** It is the image of the top exterior products of relation
> vectors in the determinant of the free cover. Thus it is independent
> of the chosen relation generators or basis. Adjoining one redundant
> module generator adds a row and a relation with last entry one.
> The other relation columns may have last entry zero, so maximal minors
> give the old ideal by expansion. Any two generating lists have their
> union as a common enlargement. Base change preserves a presentation by
> right exactness and takes minors to minors.
>
> **⟨2⟩2.** At each closed point $s$ of $S$ in the support,
> $M_s$ has a square free presentation over $R=\mathcal O_{S,s}$
> whose matrix is injective.
>
> **Proof.** Work first over an algebraic closure, or directly over
> the residue field of the projection of $s$ to $C$ for the fibre.
> Let $t$ be a local parameter at that projection. The ring
> $R/(t)$ is a discrete valuation ring by V4 applied to the smooth
> fibre. Multiplication by $t$ is injective on $M_s$ because $X$
> is flat over $C$ and $h$ is finite, so this is a localization
> of a module flat over the parameter ring. The reduction $M_s/tM_s$
> is torsion of finite length over the fibre local ring since $X$ is
> finite over $C$. Choose a surjection $R^b\to M_s$ with kernel $K$.
> Reduction modulo $t$ preserves injectivity of $K/tK\to(R/t)^b$:
> if $t v\in K$, then $v\in K$ by the injectivity just proved.
> Its image is a full-rank submodule of a free module over a discrete
> valuation ring and thus free of rank $b$. This last assertion follows
> by choosing a nonzero entry of least valuation, clearing its row
> and column by division and iterating. Lift a basis. It generates
> $K$ by Nakayama. The kernel of $R^b\to K$ reduces injectively
> modulo $t$ by the same argument because $K\subset R^b$ is
> $t$-torsion-free. That reduction is zero, so Nakayama kills the
> kernel too.
>
> **⟨2⟩3.** The determinant is a nonzerodivisor.
>
> **Proof.** The support has dimension at most one by finiteness
> over $C$. Over the fraction field of the integral surface the
> square matrix of ⟨2⟩2 is invertible. Its determinant is nonzero
> in the domain $R$.
>
> **⟨2⟩QED.** The ideal is principal and invertible by ⟨2⟩1–3,
> with the unit ideal off support. The local generators and their
> inverses as maps onto the ideal persist on neighbourhoods by finite
> presentation. Neighbourhoods of all closed points cover the surface
> since a nonempty closed subset of a projective variety over a field
> has a closed point. Use the zero divisor for the empty span.

**⟨1⟩3.** $\lambda_X=\mathcal O_S(Z_X)$ has cycle $h_*[X]_1$.

**Proof.** At a generic point of a support curve the local ring of
the smooth surface is a one-dimensional regular local ring, hence a
discrete valuation ring. Indeed its maximal ideal is generated by a
single parameter and a nonzero element cannot be divisible by the
parameter forever, since its successive quotients would generate a
strictly increasing chain of ideals. Diagonal elimination as in
⟨1⟩2 / ⟨2⟩2 gives the valuation of the determinant as the length
of the localized module. The finite algebra there is Artinian.
Its local factors have composition series with residue fields as
successive quotients. Thus the length is the sum over their generic
points of local lengths times residue field degrees. This is precisely
CH1 proper pushforward, including inseparable degrees.

**⟨1⟩4.** The label of a finite span can be computed without its generic
cycle decomposition.

**Proof.** Work over standard affine product charts.

> **⟨2⟩1.** The module $M$ has a computable presentation on each chart.
>
> **Proof.** Over an affine $U\subset C$ use the given algebra for
> $l^{-1}U$. On its product with $V\subset D$ impose the graph of $r$.
> These are the relations obtained by pulling the diagonal equations
> of $D$ back along $r\times1$ on charts. To pass from a finite
> principal cover to the affine ideal contract each local ideal after
> localization and intersect. A regular function belongs to the ideal
> precisely when it belongs on that cover. Contraction at $f$ uses
> elimination with $uf-1$ and intersection of two ideals uses
> elimination of $u$ from $uI+(1-u)J$, as seen by setting $u=0,1$
> and writing $a=ua+(1-u)a$ for $a\in I\cap J$. These eliminations
> use the block order of P08.3 ⟨1⟩3 / ⟨2⟩3. Push down by the finite
> algebra table, imposing each relation times each algebra generator
> as module relations. For composites the same tables are obtained
> by tensor product over the middle charts. If a middle chart varies,
> use the following descent calculation.
>
> **⟨2⟩2.** Finite table presentations can be joined over a principal
> cover of an affine base without choosing a global basis.
>
> **Proof.** Write the cover as $D(f_i)$. A local generator on
> $D(f_i)$ extends to a global section after multiplication by a
> power of $f_i$. Indeed transport it to each overlap and clear
> powers of $f_i$ to get local sections on the other charts.
> Their differences vanish after inverting $f_i$ and hence are
> killed by one more common power, since the cover is finite.
> The resulting tuples glue. Use all such extended generators.
> They generate after every localization and hence globally.
> Relations are the intersection of the contracted local relation
> modules, computed as in ⟨2⟩1 with module elimination. Multiplication
> is expressed in the generating list by solving the corresponding
> module membership problem, or by enumerating polynomial
> combinations and checking on the cover. For composition use this
> over $l^{-1}U$, covering by principal opens mapping into the middle
> charts, then restrict scalars along the finite table over $U$.
>
> **⟨2⟩3.** The local minors produce a homogeneous ideal for $Z_X$.
>
> **Proof.** Homogenize generators on each Segre chart and contract
> from the inverted coordinate by the elimination of ⟨2⟩1. Intersect
> the resulting homogeneous ideals. On a given chart a generator of
> its local ideal, after homogenization, belongs to the other ideals
> upon inverting this chart coordinate by agreement on overlaps.
> A common power of that coordinate therefore puts it in the
> intersection. This proves equality after localization.
>
> **⟨2⟩QED.** By ⟨2⟩1–3 and ⟨1⟩2 the ideal supplies the negative
> line for P08.4 ⟨1⟩2. Dualizing gives the desired label. This is
> an evaluation algorithm on given charts and overlap data.

**⟨1⟩5.** The span fillings generate the algebraic arrow cut.

**Proof.** Write an arbitrary line as a difference of effective
divisor lines by P08.3 ⟨1⟩1 / ⟨2⟩2. Use V3–4 to evaluate each by
its curve components with generic multiplicities. A component with
constant projection is a ruling after geometric extension, hence
projects to zero. A component nonconstant on both ends has two finite
flat maps by C2–3, hence is a span by M1. Its cycle is reproduced
by ⟨1⟩3. Over the original finite field use its integral components
over that field. Those projecting to a closed point become sums of
rulings, and the same finite-flat argument handles all others.
P08.3 ⟨1⟩7 / ⟨2⟩2 identifies the resulting equality of fillings.

**⟨1⟩QED.** Use ⟨1⟩1–5. Base change acts on presentations by tensor,
commuting with minors by ⟨1⟩2 / ⟨2⟩1. Reversal acts by the factor
swap. Disjoint union is block direct sum on modules and determinants
multiply locally. This gives all the asserted label rules.

### Diagnostics and boundary

Two graphs glue to the graph of the composite without generic choices.
A length-$d$ infinitesimal thickening of a graph, obtained by tensoring
the source with $k[t]/(t^d)$ and keeping both maps constant in $t$,
gives $d$ times its class by ⟨1⟩3. Taking only the reduced image would
misread it as one copy for every $d$. This test applies to a graph
nonconstant on both ends. The span presentation by itself still needs
a proof of compatibility with the physical null space.
