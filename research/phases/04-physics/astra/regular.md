# Which arithmetic arrows and extra factors occur on local ports?

## P04.6 · Regular modules, unit factors and their entire fibre · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, independent local restriction of the RingModel interface.

**Inputs.** (Local) The additive experiment of [P04.5](local.md), now with one *unlabelled collection* of two-copy loop settings marked as the vertex calibration family at each vertex. A graph restriction keeps this local family intact. There are no arithmetic names, multiplication operations, cyclic vectors or assumed edge labels. Test the family below. Its local overhead at a vertex of size $q$ is $q$ loop settings. (Regular target) A finite commutative unital ring $R$ with additive group $A$, including the one-element ring. The loop family consists of the settings for all multipliers $L_a:x\mapsto ax$. The physical edge $u\to v$ has an inferred additive slope $T_e$, required to be of type $x\mapsto w_e f_e(x)$ in regular coordinates with $f_e:R_u\to R_v$ unital and $w_e\in R_v^\times$.

**Output.** Recover the ring at each vertex without choosing a module generator. Recover every $f_e$ and test whether a regular coordinate realization exists. In chosen regular coordinates the ambiguity consists exactly of vertex ring isomorphisms $\alpha_v$ and units $c_v$ with
\[
 f'_e\alpha_u=\alpha_v f_e,\qquad
 w'_e f'_e(c_u)=c_v\alpha_v(w_e).
\]
Include the translation, character and phase lifts from P04.5 without imposing further equations on them. Forgetting the units in general loses measurable information. Requiring a distinguished cyclic displacement at each vertex and preserving it removes the unit gauge. Requiring each edge to transport the chosen displacement removes its unit factor as well.

**Arrows and laws.** The reconstructed pair has covariant composition
$(g,z)(f,w)=(gf,z\,g(w))$, unit $(1,1)$. On affine spectra the ring arrow is the pullback along $\operatorname{Spec}R_v\to\operatorname{Spec}R_u$. This statement uses only the ring direction. Induced observables and physical dynamics require a separate implementation. Disjoint families combine by taking both diagrams. Restriction forgets some arrows and units, not the chosen calibration on a retained site.

**Depends.** P04.5 [⟨1⟩2–6](local.md#proof) at `e70f9ff` on the same marked product ports, including its token and orientation assumptions. Local proof throughout. The calibration family is an additional measurable resource beyond the two site settings. This is a separate signature from a single doubled projective-line catalogue.

### Proof

**⟨1⟩1.** There is an intrinsic test for precisely the regular ring packets.

**Proof.** First run P04.5 on all settings, treating a loop as two copies with the same vertex coordinates and requiring distinct decoded loop slopes. At a vertex of group $A$ call the resulting subset of additive endomorphisms $\mathscr R$.

> **⟨2⟩1.** Test that $\mathscr R$ contains $0,1$, is closed under differences and composition, and commutes under composition. Test that some $a\in A$ makes $\mathrm{ev}_a:r\mapsto r a$ a bijection $\mathscr R\to A$.
>
> **Proof.** These conditions hold for multipliers by evaluating at the ring identity. Conversely they make $\mathscr R$ a commutative unital ring, and $\mathrm{ev}_a$ an additive bijection intertwining each multiplication with the given operator since $(rs)a=r(sa)$.
>
> **⟨2⟩2.** All such $a$ form a torsor under $\mathscr R^\times$.
>
> **Proof.** Fix one $a$. Every $b$ equals $r a$ uniquely. The map $\mathrm{ev}_b$ is $\mathrm{ev}_a$ after multiplication by $r$. That multiplication is bijective precisely when $r$ is a unit, since surjectivity gives a partner with product one. This includes the one-element case.
>
> **⟨2⟩QED.** The ring of operators itself requires no $a$. A regular presentation requires exactly the choice in ⟨2⟩2.

**⟨1⟩2.** Test an edge by requiring that $T_e$ send one cyclic displacement $a$ to a cyclic displacement, and that for each $r\in\mathscr R_u$ there exist $s\in\mathscr R_v$ with $T_e r=sT_e$. This is necessary and sufficient, and $s$ is uniquely determined.

**Proof.** In this statement cyclic means the bijective evaluation condition of ⟨1⟩1.

> **⟨2⟩1.** If the tests pass, evaluation on $a$ forces uniqueness of $s$.
>
> **Proof.** Two choices agree on the cyclic vector $T_e a$, hence coincide by injectivity of evaluation.
>
> **⟨2⟩2.** The map $r\mapsto s=f_e(r)$ is a unital ring homomorphism.
>
> **Proof.** The equations for $0,1$, differences and compositions are witnessed by the corresponding target operations by additivity of $T_e$ and associativity of composition. Uniqueness from ⟨2⟩1 forces all four identities.
>
> **⟨2⟩3.** For any regular coordinate choices at the endpoints there is a unique unit $w_e$ with $T_e(x)=w_e f_e(x)$.
>
> **Proof.** For source choice $a$ the image of $1$ is a unit in the chosen target coordinates by ⟨1⟩1 / ⟨2⟩2. Apply $T_e r=f_e(r)T_e$ to $a$ to get the formula. Another source choice multiplies $w_e$ by the image of a unit, also a unit since $f_e$ preserves one. Conversely the formula immediately satisfies both tests and carries every cyclic displacement to a cyclic displacement.
>
> **⟨2⟩QED.** The two tests characterize the target and recover the same $f_e$ regardless of regular coordinates by ⟨2⟩1–3.

**⟨1⟩3.** Projecting the physical groupoid to the effective additive groupoid gives exactly the isomorphisms in the output.

**Proof.** P04.5 ⟨1⟩4 gives an additive isomorphism $h_v$ on each vertex displacement group. Matching the entire loop packet says $h_v\mathscr R_v h_v^{-1}=\mathscr R'_v$. Conjugation is therefore a ring isomorphism $\alpha_v$. In regular coordinates $h_v(x)=h_v(L_x1)=\alpha_v(x)h_v(1)$. The multiplier $c_v=h_v(1)$ is a unit by ⟨1⟩1. Conversely all these maps carry the loop packets. Evaluating $T'_e h_u=h_vT_e$ at one yields the unit equation. Substitution and cancellation of this unit then gives the homomorphism equation on every $x$. Conversely those two equations imply the additive intertwining. All lifts follow from P04.5 ⟨1⟩4. A distinguished displacement is the difference of two coordinate tokens, so preserving it imposes no translation restriction. In coordinates where that displacement is one, its preservation forces $c_v=1$, and its transport forces $w_e=1$.

**⟨1⟩4.** These tests commute with identities, composites and restriction.

**Proof.** Apply $z g$ to $w f(x)$ to get $z g(w)g f(x)$, a unit times the composite since $g$ is unital. Composing with $(1,1)$ does nothing. For three arrows both parentheses give the unit $h(z)h g(w)$ multiplied by the last unit and the ring map $hgf$. If $T'h=h'T$ and $S'h'=h''S$, cancellation gives $S'T'h=h''ST$. Step ⟨1⟩3 then gives the same equations in coordinates. A restriction drops equations only on removed arrows. The operation on disjoint families is componentwise, and scalar errors of P04.5 ⟨1⟩6 are counted for all $|E|+\sum_v q_v$ edge and loop settings together.

**⟨1⟩5.** The unit decoration cannot in general be discarded or inferred from $f$.

**Proof.** Take a directed circle with identical ring $R$ and all $f=1_R$. Compare all units one to a product of units $z\ne1$, for example $-1$ over $\mathbb F_3$. The ring-map equations force the $\alpha_v$ to agree. Multiplying the unit equations around the circle cancels all $c_v$, requiring $z=1$. Thus there is no physical match by ⟨1⟩3, despite identical ring homomorphisms. On a forest the unit equations with identity ring maps can be solved from a root by multiplication and inversion.

**⟨1⟩QED.** Steps ⟨1⟩1–2 test membership and reconstruct all arithmetic arrows. Steps ⟨1⟩3–4 give the complete fibre and the composition laws. Step ⟨1⟩5 witnesses the lost datum without a cyclic reference.

### Boundary and tests

- **Failure test.** A nonunit multiplier over a nonzero ring cannot carry any cyclic displacement to a cyclic one. A semilinear intertwining equation alone would even admit the zero slope for every target arrow.
- **Composition test.** The units $-1,-1$ with identity homomorphisms over $\mathbb F_3$ give effective identity after two edges, although either edge moves the distinguished displacement. This uses ⟨1⟩4.
- **Open.** These packets contain all multipliers as *anonymous settings*. Costs grow with ring size. There is no assumed equivalence with a model that supplies only a generating subfamily or omits the local tensor ports.
