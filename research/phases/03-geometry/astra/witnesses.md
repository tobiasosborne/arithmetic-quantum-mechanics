# Can a finite laboratory detect universal descent of arrows?

**P03.12 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Proposed `P03.witness@1`. The test quantifies over finite experiments
of unbounded size. Its conclusion quantifies over **arbitrary scheme
base changes and arbitrary scheme targets**.

## Contract

**Inputs.** Let $p:Z\to X$ be a morphism of finite type schemes over
$\mathbb Z$, all rings commutative with unit. One may mark a common
finite type base ring and use maps over that base throughout the tests.
The witness $Z$ is allowed multiplicity and nilpotents. No flatness,
reducedness, smoothness or separatedness is imposed. Write $X(T)$ for
maps from $\operatorname{Spec}T$. For a ring map $A\to C$ call it
**pure** if $M\to M\otimes_A C$, $m\mapsto m\otimes1$, is injective
for *every* $A$-module $M$. A finite local ring here is nonzero.

**Output.** The following five conditions are equivalent.

* **Detection.** For every finite local $T$, $a\in X(T)$ and $0\ne t\in T$
  some finite local $T$-algebra $T'$ preserves $t\ne0$ and has a lift of
  $a_{T'}$ in $Z(T')$.
* **Injective refinement.** For every finite local $T$ and $a\in X(T)$
  there is a unital injection into one finite **local** ring $T'$ with
  such a lift. One may demand that $T'$ have an additive character
  $\chi$ with perfect pairing $(u,v)\mapsto\chi(uv)$. It suffices to
  test source rings of that form.
* **Purity.** For each affine open $\operatorname{Spec}A\subseteq X$
  and each finite affine open cover $(\operatorname{Spec}C_j)$ of its
  preimage, $A\to C=\prod_j C_j$ is pure. An affine open cover of $X$
  and one such choice per chart suffice.
* **Universal descent of maps.** For every base change $p':Z'\to X'$
  and every scheme $Y$ the diagram of sets
  \[
    \operatorname{Hom}(X',Y)\to\operatorname{Hom}(Z',Y)
        \rightrightarrows \operatorname{Hom}(Z'\times_{X'} Z',Y)
  \]
  is an equalizer. Equivalently $p$ is a universal effective epimorphism.
* **Universal schematic dominance.** After every base change, restriction
  of functions on each open of $X'$ to its preimage is injective.

**Depends.** [P03.7](jets.md) at `8a71a82`, steps 2, 3 and 6
for finite point separation and jet rings, [P03.1](cycles.md) at
`dee9d84`, step 1 for finite characters, and [sources A, B and
D](sources.md#d--charts-and-descent) for 00FN, 00IP, 01I1, 01I4,
01JB, 01JM, 01JQ, 01JR and definition 00WP. See the separate
[prior comparison](sources.md#d--charts-and-descent) for the classical
purity statements. The proof here derives each implication. No Artin
approximation, choice of compatible witness tower or external descent
of objects is used.

**Arrows and laws.** These conditions test the *input projection* of
a comparison. Any $g:Z\to Y$ constant on its kernel pair then descends
to a unique $X\to Y$. Identities, composition, pullback stability,
transport of base markings and all multiple-overlap comparisons follow
in step 9. There is no measure on the set of witnesses. Existence of a
lift after refinement is different from deterministic production in
the original coefficient ring.

## Proof of the finite criterion

**⟨1⟩1.** Injective refinement implies detection, and detection implies
the full injective refinement assertion, including the character condition.

**Proof.** The first implication is immediate since no nonzero element
can die. For the other direction use the finite ring
\[
  T^\sharp=T\oplus\widehat T,\quad
  (a,\rho)(b,\sigma)=(ab,a\sigma+b\rho),\quad
  (a\sigma)(u)=\sigma(au).
\]
Here the character group is written additively.

> **⟨2⟩1.** This is a finite local ring containing $T$ and
> $\chi(a,\rho)=\rho(1)$ gives a perfect multiplication pairing.
>
> **Proof.** It is a square-zero extension by a module, with units
> precisely the pairs with $a$ a unit by the inverse formula
> $(a^{-1},-a^{-2}\rho)$. Its pairing is $\sigma(a)\rho(b)$,
> perfect by P03.1 step 1.
>
> **⟨2⟩2.** In any finite local ring $F$ with such a pairing there is
> a nonzero element contained in every nonzero ideal.
>
> **Proof.** Write $\mathfrak n$ for its maximal ideal.
> $\operatorname{Ann}(\mathfrak n)$ is the character annihilator
> $\mathfrak n^\perp$: if $\chi(v\mathfrak n)=1$, test also all
> ring multiples of $\mathfrak n$ and use perfection. Its cardinal
> is therefore $|F/\mathfrak n|$ by P03.1 step 1. This annihilator
> has dimension one over that field. Every nonzero ideal meets it
> nontrivially by taking its last nonzero product with a power of
> $\mathfrak n$, nilpotent by P03.7 step 3.
>
> **⟨2⟩3. QED.** Extend $a$ to $T^\sharp$. Apply detection there to
> one nonzero element of that annihilator. The kernel of the resulting
> map is zero by ⟨2⟩2. Compose with $T\hookrightarrow T^\sharp$.
> Applying the sharp construction again to the target if required
> preserves the lift. The same argument only needs detection on the
> stated source rings.

**⟨1⟩2.** Detection implies purity for every indicated cover.

**Proof.** Fix an affine chart and cover in the statement. Finite covers
exist since the schemes are Noetherian by 00FN on finite type affine
charts. Let $M$ be a finite $A$-module and $0\ne m\in M$.

> **⟨2⟩1.** Some finite local quotient $T_0$ of a local ring of $A$
> preserves $m$ in $N=M\otimes_A T_0$.
>
> **Proof.** Choose a maximal ideal containing $\operatorname{Ann}(m)$.
> Then $m$ survives localisation. By 00IP applied to this Noetherian
> local ring, its maximal ideal and the finite localised module, $m$
> survives modulo some power. The quotient is finite by P03.7 steps
> 2–3. Thus $N$ is finite as a set.
>
> **⟨2⟩2.** $m\otimes1$ survives in $M\otimes_A C_j$ for some $j$.
>
> **Proof.** Form the finite local square-zero extension $T=T_0\oplus N$
> with the product of ⟨1⟩1 using $N$ in place of the character module.
> Use the point given by $A\to T_0\to T$ and detect
> $t=(0,m\otimes1)$. The lift over $T'$ has single support and so
> factors through one $\operatorname{Spec}C_j$. The resulting
> $A$-linear map $M\otimes_A C_j\to T'$ sends $v\otimes c$ to the
> product of the image of $(0,v\otimes1)$ with the image of $c$.
> It does not kill $m\otimes1$.
>
> **⟨2⟩3. QED.** The finite product $C$ therefore detects $m$.
> If an element of an arbitrary module died after tensoring, the
> vanishing would be witnessed by a finite sum of defining tensor
> relations. The finitely generated submodule containing it and all
> entries of those relations would give the same failure. This proves
> purity for all modules.

## Proof of descent

**⟨1⟩3.** A pure ring map $A\to C$ stays pure after arbitrary base
change and satisfies
\[
           A=\{c\in C:c\otimes1=1\otimes c\text{ in }C\otimes_A C\}.
\]

**Proof.** An $A'$-module after a base change $A\to A'$ tensors with
$A'\otimes_A C$ over $A'$ exactly as it tensors with $C$ over $A$.
Purity for $A$ itself gives inclusion. For an equalizing element map
the first tensor factor to the $A$-module $C/A$. This kills $1\otimes c$
and gives $\bar c\otimes1=0$. Purity for $C/A$ implies $\bar c=0$.

**⟨1⟩4.** For a pure ring map the map of spectra is surjective, and
any specialization $\mathfrak p\subseteq\mathfrak q$ in the base lifts
to some specialization in the source.

**Proof.** After tensoring with a residue field the base change is
nonzero by step 3, hence has a prime. For specialization replace
$A$ by the local domain $D=A_{\mathfrak q}/\mathfrak p A_{\mathfrak q}$
and $C$ by $E=C\otimes_A D$. Write $\mathfrak n$ for the maximal ideal
of $D$ and $K$ for the ideal of $D$-torsion elements of $E$.

> **⟨2⟩1.** $\mathfrak n(E/K)$ is proper.
>
> **Proof.** Otherwise $1$ agrees modulo torsion with a finite sum of
> multiples of elements of $\mathfrak n$. Multiply by a nonzero
> $b\in D$ killing the difference. Then $b\in b\mathfrak n E\cap D$,
> which equals $b\mathfrak n$ by purity for $D/b\mathfrak n$.
> Cancelling $b$ gives $1\in\mathfrak n$.
>
> **⟨2⟩2. QED.** Choose a prime above $\mathfrak n$ in $E/K$.
> Its localisation is a nonzero torsion-free $D$-algebra, since
> localisation preserves injectivity of multiplication by each nonzero
> element of $D$. Invert all those elements. The ring remains nonzero
> and has a prime. Contracting gives a prime below the chosen one over
> zero. Pull both back to $C$.

**⟨1⟩5.** Saturated opens of $\operatorname{Spec}C$ are preimages of
opens of $\operatorname{Spec}A$ for a pure ring map.

**Proof.** Let $O$ be a union of whole fibres which is open, with
complement $V(J)$. Its image is stable under generization by the lift
in step 4 and saturation. At any $\mathfrak q$ in the image the
localisation of $C/J$ at $A\setminus\mathfrak q$ has no prime, since
any such prime would lie over a generization outside the image. Thus
it is zero. Some $a\notin\mathfrak q$ maps into $J$, so $D(a)$ is
an open neighbourhood contained in the image by surjectivity.
Saturation proves the preimage assertion.

**⟨1⟩6.** A pure map of rings gives a universal effective epimorphism
of affine schemes, even for targets that are not affine.

**Proof.** Consider $g:\operatorname{Spec}C\to Y$ agreeing on
$\operatorname{Spec}(C\otimes_A C)$ along both projections, by 01I4.
Two points over a common point of the base lift jointly to a point
of this fibre product since the tensor product of their residue fields
over a field is nonzero. Hence $g$ is constant on topological fibres.

> **⟨2⟩1.** There is an open cover by principal $D(a)$ of the base
> such that $g$ takes the full preimage of each into some affine
> open of $Y$.
>
> **Proof.** Apply step 5 to inverse images of affine opens, then
> refine by the basis of principal opens.
>
> **⟨2⟩2.** The map descends uniquely on each such $D(a)$.
>
> **Proof.** The target affine's coordinate homomorphism to $C_a$
> takes values in $A_a$ by step 3 for the localised ring map and
> the agreement on the double fibre. This gives existence by 01I1.
> Surjectivity on spectra forces any candidate to land in that same
> open, and $A_a\to C_a$ is injective, giving uniqueness.
>
> **⟨2⟩3. QED.** On intersections, refine again into common affine
> target opens if necessary. Uniqueness gives equality. Glue by 01JB.
> Step 3 applies on every affine chart of every base change, so the
> same argument and gluing give universal descent.

**⟨1⟩7.** Purity for just one system of charts implies universal
descent of maps for $p$.

**Proof.** After an arbitrary base change take affine base opens mapping
into one of the chosen charts. The pulled-back affine pieces still cover
and have coordinate rings given by scalar extension by 01JQ–01JR.
Finite products of modules commute with this tensor product. A map
constant on the double fibre of $p'$ has the corresponding compatibility
on every pair of pieces. On their disjoint union, the affine spectrum
of the product of their rings, apply steps 3 and 6. The descended map
agrees on all pieces and hence on the preimage. Its uniqueness persists
on restriction, giving gluing by 01JB. Empty base opens have the unique
empty map.

**⟨1⟩8.** Universal descent of maps implies universal schematic dominance,
which implies detection.

**Proof.** Test uniqueness of maps into the affine line on every open
after every base change. By 01I1 this is injection on regular functions.
For detection base change along $a:\operatorname{Spec}T\to X$.
The nonzero $t$ stays a nonzero function on $Z_T$. This scheme is
finite type over the integers: restrict $a$ to an affine base chart
containing its single support and use the finite affine cover as in
step 2, with tensor products as in 01JQ. By P03.7 step 6 some finite
local point of $Z_T$ keeps that function nonzero. Its two projections
are exactly the required ring map and witness.

**⟨1⟩9.** The criteria respect units, composition and markings and give
the asserted compatible maps.

**Proof.** An identity needs no extension. For two projections satisfying
injective refinement, refine first for the base input then for its lift,
composing the two injections. A lifted input and any additional base
point over it pair uniquely in a fibre product, which proves stability
on finite type tests. Step 7 gives the arbitrary base-change conclusion.
For a map equalizing two projections, restriction of its descended map
is the unique descent of the restriction. If it was over a marked base,
the two structural maps agree after pullback and hence by uniqueness.
These identities also compare every pair of iterated base changes and
give triple coherence by uniqueness.

**⟨1⟩10. QED.** Steps 1–2 and 7–8 prove the five-way equivalence.
Steps 3–6 explain the topological as well as algebraic input. Step 9
gives the laws. Finitely many affine pieces, not a simultaneous section
of the input projection, were needed.

## Boundary and two checks

**P03.12, sharpness assertion.** Allowing arbitrary quotient refinements
loses even uniqueness. Requiring a lift in the original ring loses
genuine descent covers.

**Inputs.** Fix a finite field $k$, write $R=k[e]/e^2$, and let $k'/k$
be a nontrivial finite field extension.

**⟨1⟩1.** The projection $\operatorname{Spec} k\to\operatorname{Spec}R$
has lifts after taking residue fields of all finite local tests but is
not an epimorphism.

**Proof.** Nilpotents die in a field. The global functions $e$ and $0$
become equal after this projection, giving different affine-line maps
with equal pullbacks.

**⟨1⟩2.** The projection $\operatorname{Spec}k'\to\operatorname{Spec}k$
is a universal effective epimorphism with no lift over $k$ itself.

**Proof.** $k\to k'$ is split as a map of $k$-vector spaces by choosing
a basis containing $1$. Thus it is pure. A $k$-point would embed $k'$
into $k$, impossible by cardinality. A second such extension composes
by step 9.

**⟨1⟩3. QED.** Both failures occur for finite affine schemes. The theorem
is an image criterion with unbounded tests. It does not decide the search
for witnesses or give a descent theorem for arbitrary objects.
