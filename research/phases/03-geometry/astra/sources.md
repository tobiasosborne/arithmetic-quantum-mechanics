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
