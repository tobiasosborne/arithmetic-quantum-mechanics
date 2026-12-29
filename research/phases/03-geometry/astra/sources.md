# P03 · Primary source records

**D.Source v1.** Read locally on 29 December 2026. All Stacks citations
here refer to The Stacks Project Authors,
[Stacks Project, revision 586f51c](https://github.com/stacks/stacks-project/tree/586f51c093142ccaf24ed4c9f1e85a2cf532451e).
The tag links name the result. The linked line ranges pin the source
used, including the relevant definitions and proofs. I inspected the
source text at that revision and checked the tags against its
[tag index](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/tags/tags).
No external calculation, formal verification or proof of priority is
claimed. These sources provide algebraic geometry only. They give no
recognition theorem for phase laws.

## A · Graded algebras and their schemes

* [00FN](https://stacks.math.columbia.edu/tag/00FN),
  [Algebra, Lemma on Noetherian permanence](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/algebra.tex#L5997-L6032).
  Polynomial rings in finitely many variables, their quotients and
  localisations over a Noetherian ring are Noetherian. Used for finite
  generation of homogeneous ideals.
* [01WB](https://stacks.math.columbia.edu/tag/01WB),
  [Morphisms, proof on an affine base](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/morphisms.tex#L10490-L10580).
  For a **projective** morphism to an affine base the proof takes
  generators of the finite module on the entire base to embed the
  projective bundle in projective space. Its statement for *locally*
  projective morphisms is only local. [0A26](https://stacks.math.columbia.edu/tag/0A26),
  [Varieties, proper dimension at most one](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/varieties.tex#L9276-L9289),
  gives such an embedding over a field even starting with properness
  in that dimension.
* [03GL](https://stacks.math.columbia.edu/tag/03GL),
  [Constructions, closed subschemes in projective space](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L3005-L3066).
  The homogeneous ideal of restrictions of zero sections recovers the
  entire closed subscheme over any ring. Use
  [01N1](https://stacks.math.columbia.edu/tag/01N1) for the converse
  and compatibility of twists, and
  [07ZE](https://stacks.math.columbia.edu/tag/07ZE) for an eventual
  graded isomorphism
  ([both proofs](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L2198-L2242)).
* [01MT](https://stacks.math.columbia.edu/tag/01MT),
  [Constructions, twists](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L1814-L1848).
  When degree-one opens cover, the twisting sheaves multiply as powers
  of an invertible sheaf and have the canonical graded section maps.
  [0B5J](https://stacks.math.columbia.edu/tag/0B5J),
  [Veronese](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L2297-L2389),
  identifies Proj of a graded ring and its $d$th Veronese for $d>0$,
  carrying the new twist to the old $d$th twist with multiplication.
* [0AG6](https://stacks.math.columbia.edu/tag/0AG6) (parts 1 and 2),
  [0AG7](https://stacks.math.columbia.edu/tag/0AG7),
  [Cohomology of Schemes, two consecutive lemmas](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/coherent.tex#L3810-L3934).
  For an algebra generated in degree one by finitely many elements over a
  Noetherian degree-zero ring, coherent sheaves on Proj admit a finite
  generating system in twists via a surjection from
  a finite sum of twists. Their global sections are finite modules.
  The canonical section comparison of a finite graded module is an
  isomorphism in sufficiently high degree. In the last proof the local
  fraction tested at $f_i$ is $x_j/f_i^{d_j}$ for generator $x_j$.
  The requirement is eventual vanishing of every supported generator.
* [01NA](https://stacks.math.columbia.edu/tag/01NA),
  [Constructions, morphisms into Proj](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L2466-L2647).
  For a graded ring generated in degree one over its degree-zero ring,
  maps into Proj correspond to invertible sheaves with a graded section
  map generating in degree one, modulo isomorphisms carrying all sections.
  Quotient-line convention. No finiteness of the degree-one module over
  the integers required.
* [01N2](https://stacks.math.columbia.edu/tag/01N2),
  [Constructions, base change](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L2252-L2280).
  Scalar extension of a graded algebra along a map out of a ring acting
  in degree zero gives the scheme fibre product with the pulled-back
  twists. This says nothing by itself about all the new global sections.

## B · Finite jets

Same pinned local Stacks source and retrieval date as record A.

* [00FY](https://stacks.math.columbia.edu/tag/00FY),
  [Algebra, field of finite type over a domain](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/algebra.tex#L6617-L6639).
  A finite type field extension of a domain in the sense of an injective
  finite type ring map makes some principal localisation of the domain a
  field and is finite over it. Apply to the prime subring of a residue
  field. No localisation of the integers at one nonzero integer is a field.
* [00IN](https://stacks.math.columbia.edu/tag/00IN),
  [00IO](https://stacks.math.columbia.edu/tag/00IO),
  [00IP](https://stacks.math.columbia.edu/tag/00IP),
  [Algebra, Artin–Rees, map version and Krull intersection](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/algebra.tex#L12193-L12261).
  For finite modules over a Noetherian ring, the intersection of the image
  of a linear map with $I^n$ times its target is in the image of
  $I^{n-c}$ times its source for $n\ge c$. For a Noetherian local ring
  and a proper ideal the powers on a finite module intersect in zero.
  Applied to relations in the local ring and to germs of line sections.
* [01XZ](https://stacks.math.columbia.edu/tag/01XZ) and
  [01Y0](https://stacks.math.columbia.edu/tag/01Y0),
  [Cohomology of Schemes, coherence over locally Noetherian schemes](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/coherent.tex#L2224-L2322).
  Finite free sheaves and kernels of maps between them are coherent
  here. Use 0AG6(1) from A to twist such a kernel into a globally
  generated sheaf.

## C · Smooth charts

Same pinned local Stacks source and retrieval date as record A.

* [01V7](https://stacks.math.columbia.edu/tag/01V7),
  [02G1](https://stacks.math.columbia.edu/tag/02G1) and
  [02G2](https://stacks.math.columbia.edu/tag/02G2),
  [Morphisms, local standard presentations and dimension](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/morphisms.tex#L7190-L7246).
  Smoothness at a point over an affine base gives an affine neighbourhood
  with a standard smooth presentation over that base. For a smooth
  morphism the relative differential rank equals the dimension of
  the fibre at the point.
* [00T6](https://stacks.math.columbia.edu/tag/00T6),
  [00T7](https://stacks.math.columbia.edu/tag/00T7) (1, 2, 5),
  [Algebra, standard smooth algebras](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/algebra.tex#L37263-L37365).
  An invertible Jacobian minor for all the relations gives smoothness,
  the remaining variables give a differential basis, and base change
  preserves this presentation. These inputs identify the hypotheses
  for the finite nilpotent lifting argument.

## D · Charts and descent

Same local Stacks revision as record A.

* [01I1](https://stacks.math.columbia.edu/tag/01I1) and
  [01I4](https://stacks.math.columbia.edu/tag/01I4),
  [Schemes, maps to affines and affine fibre products](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L840-L1018).
  Ring maps out of an affine target's coordinate ring into global
  sections of the source specify exactly scheme maps to that target.
  Affine fibre products use tensor products over the common ring,
  with the two inclusions in the indicated direction.
* [01JB](https://stacks.math.columbia.edu/tag/01JB) and
  [01JC](https://stacks.math.columbia.edu/tag/01JC),
  [Schemes, gluing](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L2515-L2663).
  Open parts with inverse changes of coordinates, matching domains
  and triple compatibility glue to a scheme. Maps out glue by equality
  on the specified overlaps. Maps in can be described on the inverse
  images of the open parts.
* [01JM](https://stacks.math.columbia.edu/tag/01JM),
  [existence of finite limits](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L3009-L3090),
  [01JQ](https://stacks.math.columbia.edu/tag/01JQ) and
  [01JR](https://stacks.math.columbia.edu/tag/01JR),
  [fibre products of open pieces](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L3181-L3221).
  Inverse images of affine charts on two legs over an affine base chart
  intersect in their fibre product. This is the chart convention in
  the proofs.
* [00WP](https://stacks.math.columbia.edu/tag/00WP),
  [Sites, universal effective epimorphisms](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/sites.tex#L2329-L2350).
  Definition only. For a single arrow use the equalizer after every
  base change.

**Comparison only.** B. Mesablishvili, [More on descent theory for
schemes](https://rmi.tsu.ge/geo/open_science/annex4_docs_geo/Mesablishvili-18.pdf#page=14),
*Georgian Mathematical Journal* **11** (2004), 783–800, Theorems 5.7,
5.9, 5.11 and 6.5, printed pp. 796–799 (PDF 14–17). Read in a local
copy, 29 December 2026, SHA-256
`ad37a008974786266d864b8a1504b6db1365300074f3718ea82f3a50da1ead8d`.
The stable regular epimorphism and stable schematic dominance comparison
for quasi-compact morphisms is established mathematics. In a category
with pullbacks a regular epimorphism is a coequalizer of its kernel pair
by the universal property. The P03 proof supplies its own affine
and topological argument to expose the finite coefficient test. No
priority is claimed. No assertion about effective descent of **objects**
follows from the equalizer of maps alone.

## E · Affine localisation and algebra objects

Same local Stacks revision as record A.

* [01I3](https://stacks.math.columbia.edu/tag/01I3),
  [Schemes, standard affine opens](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L965-L982),
  [01IW](https://stacks.math.columbia.edu/tag/01IW),
  [Schemes, two affine charts](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L1981-L2004).
  A principal open has its localisation as coordinate ring. Every
  point of two affine opens lies in a third open that is principal in
  each. This does not require the entire overlap to be affine.
* [01SA](https://stacks.math.columbia.edu/tag/01SA),
  [Morphisms, affine schemes over a base and algebras](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/morphisms.tex#L1817-L1841),
  and [01LS](https://stacks.math.columbia.edu/tag/01LS),
  [Constructions, extension of scalars for relative Spec](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/constructions.tex#L467-L496).
  The contravariant equivalence of schemes affine over $S$ and
  quasi-coherent algebras on $S$ carries arbitrary base changes to
  pullback of algebras.

## F · Modules and finite covers

Same pinned local Stacks source and retrieval date as record A.

* [01I9](https://stacks.math.columbia.edu/tag/01I9) and
  [01IB](https://stacks.math.columbia.edu/tag/01IB),
  [Schemes, pullback on affine schemes](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L1241-L1275)
  and [the quasi-coherent equivalence](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/schemes.tex#L1389-L1413).
  On affines, quasi-coherent modules are modules over the coordinate
  ring and pullback is extension of scalars.
* [00NX](https://stacks.math.columbia.edu/tag/00NX) (2, 3, 7),
  [Algebra, finite projective modules](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/algebra.tex#L19038-L19147).
  Finite locally free modules are precisely summands of finite free
  modules over any commutative ring.
* [01WH](https://stacks.math.columbia.edu/tag/01WH),
  [01WI](https://stacks.math.columbia.edu/tag/01WI),
  [Morphisms, finite morphisms](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/morphisms.tex#L10974-L11038)
  and [02KA](https://stacks.math.columbia.edu/tag/02KA),
  [finite locally free definition](https://github.com/stacks/stacks-project/blob/586f51c093142ccaf24ed4c9f1e85a2cf532451e/morphisms.tex#L12377-L12389).
  Test on a target affine cover by requiring affine inverse images and
  module finiteness of the algebras. Keep the extra locally free
  hypothesis for degree. No identification of arbitrary finite flat
  morphisms with finite locally free ones is made without hypotheses.

**Comparison only.** B. Mesablishvili,
[Pure morphisms are effective for modules](https://arxiv.org/pdf/1206.3439#page=5),
arXiv:1206.3439v1, Theorem 2.4, pp. 5–6, read in a local copy on
29 December 2026, SHA-256
`71fcd511a8f05581e4acf175bf75da38495e164d8ba7a8758454bccec16eb090`.
The theorem already proves the equivalence of purity and effective
module descent for commutative rings. P03 gives a direct finite
linear-system proof to connect the equivalence to the measured
refinement criterion. None of the cited literature is treated as
supplying the quantum address inputs.
