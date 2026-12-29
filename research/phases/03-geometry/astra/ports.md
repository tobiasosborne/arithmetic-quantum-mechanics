# Can the affine and scalar ports use the same preparations?

**P03.13 · proposed · Astra 6.3 · 2026-12-29 · v1.**
The coefficient and arrow part of `P03.address@1`, before any
descent. Use [P03.10](qubits.md) at `7ca8ac4` and
[P03.11](coprime.md) at `ee05ac6`, including P03.3 step 1, plus
[P03.1](cycles.md) at `dee9d84` step 1 and
[01I1](sources.md#d--charts-and-descent) at `3fec2be`.
The projective comparison additionally uses
[P03.4](projective.md) at `4ab6030` and
[P03.5](comparisons.md) at `2186c8b`. No other phase imported.

## Contract

**Inputs.** An accepted address law, with the full dual for canonical
reconstruction or a separating stable dual as in P03.10. On the affine
subclass require the two intrinsic tests

* $V$ is a free rank-one module over the recovered scalar ring $R$,
* the induced $\operatorname{Sym}_R^2 V\to U$ is an isomorphism.

Include the zero ring by a separate single-outcome trivial chart for
the empty affine. Charts are allowed to be empty. Work with sets and
rings in a fixed universe. An address set may be infinite.

**Output.** All commutative unital rings with their affine spectra,
contravariantly all scheme maps between them, all positive-degree
comparison slots for P03.5 including infinite groups, and a physical
equality test on every **finite** coefficient ring. Complexity statements
below condition on an exact chart. No assertion about recognising an
infinite table after finitely many calls.

**Arrows and equivalence.** A repeatable two-port readout implements an
unknown additive coupling by comparison with the rows on a second
calibration port. Permitted gauges are a common change on the shared
handle set, a change of each recovered chart with its transported wiring,
and common projective unitary changes on the qubit. Use classes of
successful lists as in P03.5. Physical stabilizers at the object level
are those of P03.10 step 7 and P03.11 step 6. A restricted dual is
remembered when comparing *raw* realisations. It is forgotten on the
decoded coefficient and section interfaces.

## Proof

**⟨1⟩1.** The affine tests identify exactly the multiplication tensors
of rings, with their optional dual choices.

**Proof.** Choose any module generator $v$. Then $a\mapsto av$ and
$b\mapsto b m(v,v)$ identify the product with $(a,b)\mapsto ab$ on $R$.
A new generator scales the first coordinate by a unit and the second
by its square. Conversely for any ring $R\ne0$, multiplication has
zero radical, generates $R$, and $m(ax,y)=m(x,dy)$ for additive $a,d$
forces both to multiply by one element by setting $x=1$ then $y=1$.
Thus (S),(U) hold, and P03.10–11 apply. P03.11's scalar quotient
gives exactly the ring isomorphisms when the full dual is used. For
other duals retain precisely the isomorphisms carrying the chosen subgroup.

**⟨1⟩2.** On a finite nonzero ring in this chart there is a uniform
two-qubit test for each of $a+b=c$, $ab=c$ and $a=c$. It has no false
rejection and false acceptance at most $(3/4)^L$ after $L$ independent
trials with ideal devices.

**Proof.** Use the two-row, three-column address law. Sample one
character $\chi$ uniformly in the full additive dual. Put $\chi$ in
entries $(1,1),(2,2)$ of the character array and trivial characters
elsewhere. Use the same array in the reference preparation. The following
table gives the two other address handles.

| Test value | First port | Second port |
| --- | --- | --- |
| $a+b$ | $(a,b)$ | $(1,1,0)$ |
| $ab$ | $(a,0)$ | $(b,0,0)$ |
| $a$ or reference $c$ | $(a,0)$ or $(c,0)$ | $(1,0,0)$ |

> **⟨2⟩1.** For the row of value $w$, comparison with row $c$ by the
> antisymmetric projection gives probability
> $(1-\operatorname{Re}\chi(w-c))/4$.
>
> **Proof.** The ray phases in these coordinates are $\chi(w)$ and
> $\chi(c)$ by P03.10. The antisymmetric projection is half the identity
> minus half the swap. Insert the overlap formula of P03.10 step 2.
>
> **⟨2⟩2. QED.** The average is zero for equality and $1/4$ otherwise
> by P03.1 step 1 applied to the dual. Invert all phases and the real
> overlap is unchanged. Reject on the first antisymmetric outcome.
> This proves the claimed error, using two qubits per trial and fresh
> independent character choices. For at most $N\ge1$ certified comparisons
> with fresh randomness conditional on all earlier choices, the probability
> of any error is at most $N(3/4)^L$ by summation.

**⟨1⟩3.** A fixed signature tests arbitrary additive couplings
$A:G\to H$ even for infinite abelian groups. It uses no duality
isomorphism for infinite discrete groups.

**Proof.** Use a separating subgroup $K\le H^\vee$ as a calibration
register, for example the full group. Such subgroups exist by the
character extension argument of P03.10 step 1. Include a reference
panel at addresses $(h,z)$ and a comparison panel at $(v,z)$ for
$h\in H,v\in G,z\in K$. Group handles are wired to the decoded ports.
The $z$ handles are shared, repeatable and initially unnamed.

> **⟨2⟩1.** Apply the rank-at-most-two qubit test of P03.10 step 2 to
> both panels jointly. Normalise the reference phase at the zero row to
> $1$, requiring that row constant. Test that the reference columns are
> precisely distinct characters of $H$ forming a subgroup separating $H$.
>
> **Proof.** The planar realisation determines the entire normalised
> table up to simultaneous inversion. These properties hold exactly
> for the indicated reference model, since its entries are $z(h)$.
> A common inversion simply renames the characters.
>
> **⟨2⟩2.** Require every comparison row to occur as a reference row
> and multiplication of comparison rows to implement addition in $G$.
>
> **Proof.** The reference rows are distinct by separation, so a
> comparison row specifies a unique $A(v)$. The product test is
> additivity by separation again. Conversely the qubit phases $z(A(v))$
> implement every additive map and pass both tests. For trivial $H$
> the assertion reduces to the unique zero row. If inverse gauges are
> kept, the carrier freedom is exactly the planar and collinear freedom
> of P03.10 step 7, with the stabilizer of a lone ray also a circle.
>
> **⟨2⟩3. QED.** The image test deliberately includes *occurrence*
> of the row in $H$. A general character of the character port need
> not have this property. Thus no extra completion is reconstructed.

**⟨1⟩4.** For projective presentations apply step 3 to
$G=V_Y,H=M_{X,d}$. It gives the same comparison classes as P03.5
in its full algebraic range, using only qubit readouts.

**Proof.** Both witnesses give literally the additive maps $A_i$
required there. All three tests, mixed comparisons and the substitution
formula use exactly these maps. The converse of step 3 realises any list.
On the finite overlap this conversion and its inverse fix each decoded
map. They require new preparations, with one reference row per element
of $H$, one comparison row per element of $G$ and one column per
character used. Neither is asserted to be a unitary between carriers.

**⟨1⟩5.** On arbitrary affine charts with no Noetherian hypothesis the
same three tests and equality relation of P03.5 give all unital ring
maps, with all possible lifts.

**Proof.** In the affine identifications put every positive group equal
to its ring and every product equal to ring multiplication. Let $A_i:S\to R$
be the additive slots of the same degree. Put $a_i=A_i(1)$.

> **⟨2⟩1.** The $a_i$ generate the unit ideal of $R$.
>
> **Proof.** Coverage says all values $A_i(v)$ together generate it.
> The product test gives $A_i(v)^2=a_i A_i(v^2)$ by comparing with
> the product $1\cdot v^2$. Thus a maximal ideal containing all $a_i$
> would contain every value.
>
> **⟨2⟩2.** There is a unique unital homomorphism $\phi:S\to R$ with
> $A_i(v)=a_i\phi(v)$.
>
> **Proof.** Choose $r_i$ with $\sum r_i a_i=1$ and put
> $\phi(v)=\sum r_i A_i(v)$. Agreement with one argument $1$ yields
> $A_j(v)=a_j\phi(v)$. This also forces uniqueness. Additivity and the
> unit are immediate. For each $i$ the product test says
> $a_i^2(\phi(vw)-\phi(v)\phi(w))=0$. The squares still generate the
> unit ideal by the maximal ideal criterion.
>
> **⟨2⟩3. QED.** Conversely every such homomorphism and generating
> tuple of coefficients gives a passing list. Mixed agreement holds
> precisely when the two homomorphisms agree, by taking one argument
> $1$ and using that products of the two generating tuples generate.
> Substitution for a second list $b_j\psi$ of degree $e$ gives
> $a_i^e\phi(b_j)(\phi\psi)$, so composition is ordinary composition.
> Identities are one-slot units. The same equations hold for zero rings
> with the empty-chart convention.

**⟨1⟩6. QED.** Step 1 and 01I1 give the affine objects and step 5
their contravariant scheme arrows. Steps 2–4 give the tester and the
projective comparison adapter, with the stated costs and gauges.

## Failure test for the infinite interface

**P03.13, auxiliary assertion.** Testing just character behaviour in
both ports can accept maps to a completion.

**Inputs.** $H=G=\mathbb Z$ and $K=\mathbb Q/\mathbb Z$ evaluated by
$\rho_z(n)=\exp(2\pi i n z)$.

**Output.** There is a bicharacter on $G\times K$ whose first row
does not occur in the reference table.

**⟨1⟩1.** Every $z$ splits uniquely as $z_2+z_o$ of 2-power and odd
orders, respectively.

**Proof.** Apply Bézout's identity to the two factors of its order.
Uniqueness follows from coprimality, and the projections are additive.

**⟨1⟩2. QED.** Use $\exp(2\pi i n z_2)$, a bicharacter. An integer
producing the row at $n=1$ must be divisible by every odd integer and
be odd by testing $z=1/2$. This is impossible. The occurrence test in
step 3 excludes it.
