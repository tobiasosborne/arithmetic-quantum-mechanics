# Can two independently constructed diagrams be compared coherently?

P07.5 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.graded@1`, a sufficient test for uniqueness with the weighted update.
The test can be applied **after** constructing the complexes. It does not
choose any modes.

## Definitions and record

Use the pair complexes and product $\mathcal W^\bullet$ of
[P07.4](equivalence.md#p074--comparing-objects-and-all-their-maps)
at `3d63d6a`, ⟨1⟩1. Composition is read from right to left. Use a field
$k$ and complexes with a single commuting update. Work in a small diagram
or fix a universe. There is no topology, positivity or dagger hypothesis.
Keep the charge if present. A grading-preserving change of coordinates
conjugates objects and arrows.

For an ordinary indexing category $\mathcal A$ use the following specific
meaning of **coherent diagram**. For each object take a complex with update.
For each nonempty list of composable arrows written $a_m,\ldots,a_1$,
take a map $u(a_m,\ldots,a_1)$ in the pair complex, of degree $1-m$
between the endpoint objects. Its differential is a signed sum over the
$m-1$ gaps. At the $j$th gap from the **left** take $(-1)^{j-1}$ times
the difference between

* the product of the values on the left list and the right list, and
* the value on the shorter list obtained by composing the adjacent arrows.

Require the unit list of length one to have value $(1,0)$ and every
longer list containing an identity to have value zero. No linearity in
the set of arrows is needed. A strict diagram gives this type by using
zero on longer lists. A comparison is such a diagram on
$\mathcal A\times[1]$ with the two given diagrams at its ends, where
$[1]$ has one nonidentity arrow $0\to1$. It is an equivalence if every
vertical edge acts invertibly on cohomology. Further comparisons use
products with more copies of $[1]$.

## P07.5 · Separated cohomological degrees

**Inputs.** An assignment of objects as above. Assume finite-dimensional
cohomology in each charge and degree and the following separation condition
on the entire assigned collection. For every ordered pair of objects $C,D$,
common charge and $i>j$, there are relatively prime polynomials over $k$
annihilating the updates on $H^i(C)$ and $H^j(D)$ respectively. No
diagonalizability is required. Include tensor products among the tested
objects whenever they occur. Give a functor on the graded cohomology spaces
with their updates and, optionally, coherent lifts already fixed on
subcategories agreeing on intersections.

**Output.** Every such functor lifts to a coherent diagram on the actual
complexes, extending the given lifts. Any two lifts of the same functor
admit a comparison over the identity on cohomology. All compatible
higher comparison boundaries over a given cohomology diagram fill in
the above sense. In particular a natural isomorphism of graded survivors
of two independent diagrams has a coherent lift. The localized comparison
on each arrow is unique. The conclusions apply at every update power
for which the same test holds. A sufficient condition for all positive
powers and tensor words is that after scalar extension to an algebraically
closed field with an absolute value the eigenvalues in degree $i$ all have
modulus $q^{i/2}$ for one $q>1$. This last assertion is a criterion,
without inferring such a bound from any trace law.

**Dependencies.** P07.4, `3d63d6a` ⟨1⟩1–4, 6–7, on the same pair
complexes, including P07.3 `18ea20d` ⟨1⟩2 and 5 for plain complexes.
No assumption on lifting arrows is imported from P06 or P08.

**⟨1⟩1.** On $L_H^b$ for $b<0$ the difference $T_H$ of the two update
actions is invertible.

**Proof.** On maps from degree $i$ to $i+b$ let $R$ be precomposition by
the source update and $L$ postcomposition by the target update. They
commute. If $P(R)=0$, $Q(L)=0$ and $U P+V Q=1$ by polynomial division,
then $U(L)P(L)=1$. The difference $P(L)-P(R)$ is $(L-R)$ times a polynomial
in the two commuting operators by the difference of powers formula. This
gives a two-sided inverse to $L-R$. Apply it componentwise even if the Hom
is a product over infinitely many degrees.

**⟨1⟩2.** All negative cohomology of every pair complex vanishes and
degree zero is precisely the graded intertwiners.

**Proof.** In degree $b$ a cycle satisfies $\delta a=0$, $Ta=\delta b'$
with second entry $b'$. Exactly as in P07.4 ⟨1⟩3, the first entry ranges
over $\ker T_H$ in degree $b$ modulo boundaries, using P07.4 ⟨1⟩2 to lift
a closed map. If its class vanishes, subtract $\partial(r,0)$ to leave a
closed second entry modulo $\operatorname{im} T_H$ in degree $b-1$.
Both terms vanish for $b<0$ by ⟨1⟩1, and in degree zero only the kernel
in degree zero remains.

**⟨1⟩3.** The prescribed right side for a list of length $m\ge2$ is a
cycle once the equations on shorter lists hold.

**Proof.** Think of each gap as still free, split into a product, or
contracted by composition.

> **⟨2⟩1.** Applying the differential to a term with a gap already
> resolved resolves one further free gap with sign given by the number
> of free gaps preceding it, and an additional minus for contraction.
>
> **Proof.** For a contracted list this is the shorter-list equation.
> For a product of lists the signed Leibniz law of P07.4 ⟨1⟩1 gives the
> sign of the degree of the left list on differentiating the right.
> That degree has the parity of the number of free gaps on the left.
>
> **⟨2⟩2.** Resolving two distinct gaps in either order gives opposite
> coefficients on the same expression.
>
> **Proof.** The earlier gap, when resolved first, removes one preceding
> free gap from the later one's sign. The contraction signs depend only
> on the two choices. Two contractions agree by associativity in
> $\mathcal A$, two splits by associativity of the pair product, and
> one of each composes two adjacent arrows in the same factor of the
> product.
>
> **⟨2⟩QED.**
>
> **Proof.** Pair all terms of the differential by ⟨2⟩1–2.

**⟨1⟩4.** The zero prescription on longer lists containing identities
satisfies these equations.

**Proof.** With an identity at one end only a split isolating it and a
contraction next to it can contribute. They cancel by the unit property.
An interior identity cannot be isolated by one split. The two contractions
next to it give the same shorter list with opposite signs. Any surviving
identity in a longer sublist gives zero by the shorter-list prescription.
This also covers two identities in a length-two list by the unit property.

**⟨1⟩5.** The lift exists relative to the indicated subcategories.

**Proof.** Preserve all given values. On other single arrows choose closed
representatives using ⟨1⟩2, using the given unit rule. For length two,
the difference of the product and the composite has trivial class by
functoriality on cohomology and ⟨1⟩2. Choose a primitive for that difference
under the pair differential. For length $m>2$, the cycle of ⟨1⟩3 has
degree $2-m<0$ and is a boundary by ⟨1⟩2, so make the same choice.
Use ⟨1⟩4 for identities. A fixed subcategory contains all products and
substrings needed in its equations. Thus induction in length cannot
disturb the prescribed values.

**⟨1⟩6.** The comparison and higher boundary assertions follow.

**Proof.** A natural transformation on cohomology supplies a functor on
$\mathcal A\times[1]$ by either composite on a mixed edge, equal by
naturality. Apply ⟨1⟩5 relative to both ends. Invertible vertical maps on
cohomology are isomorphisms in the localization by P07.4 ⟨1⟩4 and 6.
Use the same argument on $\mathcal A\times[1]^r$ relative to its specified
faces whenever a common underlying functor is given. This includes two
lifts of the same comparison by using a constant new direction on
cohomology and identity comparisons on the other fixed faces. The latter
are pullbacks along the coordinate projection, with units handled by
⟨1⟩4. Uniqueness of localized arrows is ⟨1⟩2.

**⟨1⟩7.** The modulus criterion suffices on tensor words and powers.

**Proof.** Over an algebraically closed extension, successively choose
an eigenline and triangularize its quotient to triangularize each finite
update. The tensor basis gives diagonal entries that are products, and
powers raise each entry to that power. By P07.3 ⟨1⟩5 the cohomology of a
tensor word is the graded tensor of the cohomologies. For total degree
$i$ and common power $s$ all entries therefore have modulus $q^{si/2}$.
For finite cohomology per charge and degree (as required also on the
tensor words), distinct degrees have disjoint spectra. The product of
the linear factors along a triangular diagonal kills the operator by
successively lowering the invariant flag, in reverse order. This product
is its characteristic polynomial, which is defined over $k$ by the
determinant. The two such polynomials are relatively prime over $k$ since
they have no common root in the extension. The same test applies to any
stable subquotient by triangularizing along its underlying invariant flag.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–6 give existence and the precise senses of uniqueness
and higher comparison. Step ⟨1⟩7 supplies the stated sufficient condition.
Under field extension relatively prime polynomials remain so by the same
Bézout identity. Passing to each common power commutes with localized
composition by P07.4 ⟨1⟩7. Where separation holds there, the composite
is the unique lift of the composite on cohomology.

## Tests and exclusions

* With the same eigenvalue in adjacent degrees, the identity-update
  example of [P07.4](equivalence.md#diagnostics-and-limits) has two different
  localized lifts of the identity on cohomology. Repeated eigenvalues
  **within** a degree have no such effect on ⟨1⟩1.
* For a square of two successive merges between tensor words, both
  parenthesizations have one cohomology map by associativity. The length-two
  comparisons in ⟨1⟩5 relate both to the common composite. At length three
  the two ways of using the comparisons bound the specified higher
  homotopy by ⟨1⟩3–5.
* This comparison uses ordinary indexing categories, with tensor words
  included as objects and the structural operations as arrows. It does
  not assert strict equality of chosen representatives, a strict diagram
  of Hilbert-space instruments or an operadic rectification theorem.
  Powers are tested at each common base. Comparing full systems of
  higher homotopies across different bases requires specified transition
  functors. No separation or purity theorem is assumed in the construction
  of the underlying complexes.
