# Which equivalence is forced by all surrounding experiments?

**P06.7 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1 on P06.matrix@1. The conclusion is about the signed
tensor category before any choice of positive realization.

## Target and variance

Write $A=(X,m)$, $B=(Y,n)$, $C=(Z,l)$ for pure smooth proper
schemes with shifts as in [the grammar](grammar.md#boundaries-and-histories)
at 8ee1108. For $R=\mathbb Q$ or $\mathbb C$, set
$$
  H(A,B)= CH_{d_X+m-n}(X\times Y)\otimes_{\mathbb Z}R.
$$
Use the conventions that dimensions outside the possible range give
zero and all transverse products, rearrangements and diagrams below
are over $k$. Intersection uses refined pullback, also when the
intersection is not transverse. Set
$$
  b\circ a=(p_{13})_*(p_{12}^*a\cdot p_{23}^* b),\qquad
  t_A(a)=\deg(a\cdot[\Delta_X])\quad (a:A\to A).
$$
Write $b^t$ for the corresponding class with its factors exchanged.
Numerical equivalence means annihilation by degree against *every*
complementary cycle on the same product. The comparison category
$\mathcal N_k$ is obtained from these groups modulo numerical
equivalence, then adjoining finite sums and all images of idempotents.
On projective inputs this is the covariant convention for numerical
motives. On arbitrary proper inputs this paragraph specifies the
extension being compared. It need not assume any projective model.

## Correspondence theorem

**Inputs.** All presentations and all complements of the grammar.
Use the rescaled exact scalar, including the limits of P06.5 when needed.
Arbitrary nominal labels on a finite presentation carry no observation.
Hold fixed the geometric wires, their shifts and chart laws. All fields
are finite in the experiment. No point counts or correspondences supplied.

**Output.** The additive idempotent completion *after* contextual
quotient is canonically equivalent over these wires to $\mathcal N_k$.
The equivalence is rigid symmetric monoidal, preserves $t$, and takes
a graph history to its covariant graph. The reflected dual is transpose
and scalar conjugation. With unchanged boundary labels this is also a
dagger on the subcategory of arrows between labels with equal $d+2m$,
before splitting projections. On self-adjoint projections use the induced
dagger. For arbitrary idempotents the image object reflects to the image
of the reflected idempotent. There is no claim of positivity of $t$.

**Depends.** Local proposed [P06.6](leading.md#leading-support-theorem),
8653fff, steps ⟨1⟩1–6 including the P06.4–5 control and convergence
hypotheses. External [C](sources.md#c--local-resolutions-and-ranks),
500a657, [K](sources.md#k--support-and-product), 8653fff, and
[I](sources.md#i--intersection-operations) in the source register of
this statement. P06.1 is comparison only. The proof checks the entire
context family directly.

**⟨1⟩1.** On smooth proper schemes the exterior product of two classes
is the product of their two flat pullbacks to the product scheme.

**Proof.** By linearity take integral representatives $Z_1,Z_2$ in
the factors. The two pulled-back structure sheaves have derived tensor
equal to $\mathcal O_{Z_1\times Z_2}$ in degree zero. On affine
rings $R_1,R_2$, pull a free resolution of the first quotient to
$R_1\otimes_k R_2$. Tensoring with the second pulled-back quotient
is tensoring the original resolution over the field with that quotient,
which is exact off degree zero. Apply P06.6 ⟨1⟩2 to the component of
codimension the sum of the codimensions. The two leading classes are
the flat pullbacks by I, Lemma 14.4. The resulting product class is
the exterior product by K, Lemma 61.1.

**⟨1⟩2.** An open monomial $G:A\to B$ has a class
$\Phi(G)\in H(A,B)$ given by the following rule. Use one copy of
the corresponding scheme per interior edge and per free port. Let
$P$ be their product, $p:P\to X\times Y$ its projection to free
ports, and $r_v:P\to S_v$ the tuple of incident coordinates at vertex
$v$. Take
$$
       \Phi(G)=p_*\!\left(\prod_v r_v^![M_v]_{a_v}\right).
$$
Use equality vertices on bare wires. On closed monomials the result
equals $W$.

**Proof.** Pullbacks between these smooth products exist by I, including
where $r_v$ repeats a coordinate. The vertex codimension is
$d_{{\rm out},v}-m_{{\rm in},v}+m_{{\rm out},v}$. Let $D'$ be the
sum of the interior edge dimensions. These codimensions sum to
$D'+d_Y-m+n$. Since $\dim P=D'+d_X+d_Y$ the product has
dimension $d_X+m-n$. Proper pushforward preserves this dimension or
gives zero. On a closed monomial $P=V$ and each $r_v$ is the
diagonal of P06.6 followed by a projection. By ⟨1⟩1 and I, Lemmas
59.6 and 62.3, the product is the refined diagonal pullback of the
exterior class. Its degree agrees with P06.6 by I, Lemma 62.6 and
functorial proper pushforward.

**⟨1⟩3.** Equality vertices can be inserted or removed along an edge
without changing $\Phi$. More generally a graph vertex substitutes
the corresponding morphism into a coordinate when that output is
integrated out.

**Proof.** Subdivision replaces a variable $x$ by variables $x,x'$
and inserts the class of $x'=x$. For the graph situation it inserts
$x'=f(x)$. The graph with any spectator coordinates is a regular
closed immersion $i$ by C, being a section of a smooth projection
with separated target. Its class is the flat pullback of the graph
by I, Lemma 14.4. If $\beta$ is the product of remaining factors,
I, Lemma 62.6 gives $\beta\cdot[i]=i_*i^!\beta$.
Forgetting $x'$ after $i$ is the identity. Multiplicativity and
composition of refined pullbacks in I give exactly the substituted
tuple in every remaining factor. This includes self-loops and edges
incident to one vertex twice. A bare closed circle retains one equality
vertex.

**⟨1⟩4.** For two compatible histories $\Phi(G_2G_1)$ is precisely
the convolution of their two classes. Tensor is exterior product in
the boundary order.

**Proof.** Use the product projection identity below.

> **⟨2⟩1.** For proper smooth factors $U,V$, smooth proper base
> $T$, classes $u$ on $T\times U$ and $v$ on $T\times V$,
> the product on $T$ of their pushforwards equals the pushforward
> from $T\times U\times V$ of the product of their pullbacks.
>
> **Proof.** Write $a,b$ for the two projections to $T$.
> By the projection formula $a_*u\cdot b_*v=a_*(u\cdot a^*b_*v)$.
> Apply flat base change to the cartesian square of $a,b$.
> Replace $a^*b_*v$ by the push of the pullback of $v$ from
> the product. Apply the projection formula a second time and
> compose the pushes. All three identities are in I.
>
> **⟨2⟩2.** Gluing along $B$ has the claimed convolution formula.
>
> **Proof.** Set $T=X\times Y\times Z$. For each subgraph pull
> its class to $T$ using the corresponding projection. Flat base
> change in I expresses that pullback as projection from $T$ times
> its own interior variables. Use ⟨2⟩1 for these two sets of variables
> and finally push along $p_{13}$ to forget $Y$. The operation
> integrates precisely the variables internal to the glued graph.
>
> **⟨2⟩3.** Juxtaposition gives the exterior product.
>
> **Proof.** Repeat ⟨2⟩2 on the product of the two outer boundaries
> with disjoint free variables and no final forgetting, then apply
> ⟨1⟩1.
>
> **⟨2⟩QED.** The two operations take the asserted forms. An arbitrary
> linear combination is treated by expansion.

**⟨1⟩5.** The assignments are functorial for maps of schemes and for
rigid symmetric monoidal wiring.

**Proof.** Use the following checks before quotienting.

> **⟨2⟩1.** Graphs take identities to diagonals and composites to
> convolution.
>
> **Proof.** A graph quotient has the graph's fundamental class by
> K, Lemma 10.3. In $X\times Y\times Z$ the two pulled-back graphs
> for $f:X\to Y$, $g:Y\to Z$ are $\Gamma_f\times Z$ and
> $X\times\Gamma_g$. Both are smooth. Their scheme intersection
> is the image of $(1,f,gf)$, isomorphic to $X$, of the expected
> dimension $d_X$. Apply I, Lemma 62.5 on each integral component.
> Smooth schemes are regular, so their components are disjoint and
> their local rings Cohen–Macaulay. The projection to $X\times Z$
> is an isomorphism onto the graph of $gf$. The identity is the
> diagonal by definition.
>
> **⟨2⟩2.** Associativity, units, interchange and symmetric constraints
> hold on the entire correspondence spaces.
>
> **Proof.** Successive gluings in either parenthesization have the
> same interior variables and factors by ⟨1⟩2 and ⟨1⟩4. Step 3
> removes identity subdivisions. Independent gluings before or after
> juxtaposition give the same graph. Reordering ports acts by the
> corresponding permutation of coordinates, so all constraint diagrams
> reduce to permutation identities. Every class has a linear lift by
> P06.6 ⟨1⟩6.
>
> **⟨2⟩3.** The stated duals, cups, caps and trace are the rigid ones.
>
> **Proof.** With $A^\vee=(X,-d_X-m)$, the two diagonals for
> $\mathbf 1\to A\otimes A^\vee$ and
> $A^\vee\otimes A\to\mathbf 1$ both have exactly the required
> dimension $d_X$. Either triangle is a single through wire with
> equality subdivisions, so step 3 reduces it to the identity.
> Closing an endomorphism with the symmetry, cup and cap therefore
> identifies its two copies of $X$. On a single vertex this is
> $\deg(a\cdot[\Delta_X])$ by P06.6. For a composite the same
> formula follows by ⟨1⟩4 and the linear lifts in ⟨2⟩2.
>
> **⟨2⟩4.** The transpose has the asserted typing and reverses
> composition.
>
> **Proof.** The budget from $B^\vee$ to $A^\vee$ is
> $d_Y-d_Y-n+d_X+m=d_X+m-n$. At unchanged labels the reverse
> budget $d_Y+n-m$ agrees precisely for equal $d+2m$.
> Exchanging the outer variables in ⟨1⟩4 exchanges the two factors
> of the convolution with the middle variable unchanged. Intersection
> commutes and the two transposes cancel on repeating. Conjugation
> is compatible because the formulas on geometric generators are
> rational. Dualizing a tensor reverses the order using the symmetry.
>
> **⟨2⟩QED.** These are the required functor laws. In particular
> $\mathbf L^m\otimes\mathbf L^n=\mathbf L^{m+n}$ with inverse
> shift $-m$. A probe pullback can be written as the dual of the
> forward graph with these label shifts.

**⟨1⟩6.** A surrounding experiment for $G:A\to B$ with the hole
used once gives exactly
$$
  \deg_{X\times Y}\big(\Phi(G)\cdot\Phi(H)^t\big)
$$
for a complementary history $H:B\to A$. Conversely every such
history gives a closing experiment.

**Proof.** Cut the wires incident at the hole, adding the identity
vertices of step 3 if a wire directly joins two exposed ports. The
remaining graph has the stated reverse boundary, including any disjoint
closed components. Apply ⟨1⟩4 / ⟨2⟩1 with $T=X\times Y$ and the
two sets of interior coordinates. Then integrate $T$ to a point.
By step 2 this is the scalar of the whole graph. The converse joins
the two boundaries. Reflection conjugates or permutes the same set of
tests by step 5 / ⟨2⟩4. For multiple occurrences replace one at a
time by linearity or conjugate-linearity.

**⟨1⟩7.** The kernel of equality under all contexts is exactly the
preimage of numerical equivalence. After the quotient the class map
is fully faithful and onto the named objects.

**Proof.** The complementary dimension on $X\times Y$ is
$d_Y+n-m$. This is precisely the budget for $H$ in step 6.
P06.6 ⟨1⟩6 realizes representatives of every cycle of that dimension
on $Y\times X$. The degree tests of step 6 thus have joint kernel
equal to the stated preimage. Surjectivity on forward classes follows
from the same lift argument. In particular numerical equivalence is a
tensor ideal here, since placing an inserted null history in an enlarged
wiring still tests it in a context. The same proof over $\mathbb Q$
commutes with extending coefficients to $\mathbb C$. A finite list
of complex coefficients can be expanded in a basis of its rational
span. Vanishing of each rational test then holds component by component.

**⟨1⟩8.** Finite sums and splitting idempotents preserve the asserted
comparison and all contextual tests.

**Proof.** For sums, arrows are matrices and one can test each entry
by the corresponding reverse matrix unit. For $e^2=e$ on $A$
and $f^2=f$ on $B$ use the corner $fH(A,B)e$ modulo the
already proved ideal, with identity $e$ on the first image.
For an arrow $u=fue$ in that corner and any $v:B\to A$, cyclicity
from step 6 gives $t_A(vu)=t_A((evf)u)$. Thus restricted tests
still separate. Tensor of idempotents is idempotent by interchange
and transposition carries idempotents to idempotents. For the dual
image restrict the cup and cap by $e,e^t$. Sliding $e$ through
an equality pair transposes it by steps 3 and 5, so the two triangles
now reduce to $e^2=e$ and $(e^t)^2=e^t$. Full faithfulness in
step 7 gives the same matrices and idempotents on both sides.
No lift of an idempotent through rational equivalence is required.

**⟨1⟩QED.** Steps 1–5 construct the correspondence calculus and
step 6 identifies every scalar context. Steps 7–8 prove the equivalence
including the stipulated completions and the image description.

## Adapters, choices and tests

The producer uses exact grammar histories. The consumer obtains the
covariant numerical category over the same base. Under the usual
contravariant convention of I, send $(X,m)$ to the opposite of
$h(X)(-m)$ and transpose arrows. On $X\times Y$ the codimension is
$d_Y-m+n$, exactly the degree from $h(Y)(-n)$ to $h(X)(-m)$
there. The reversal law is ⟨1⟩5 / ⟨2⟩4. This is a dictionary of
conventions on projective inputs.

All choices of lifts of a prescribed arrow form a coset of the kernel
in step 7. A recalibration transporting the atlas acts by transport of
modules on the two factors. No further arrow ambiguity survives.
Automorphisms in the completed category are the invertible elements
of the corresponding numerical endomorphism corner, usually more
than the image of geometric automorphisms. Identification of underlying
spaces from that category is not asserted. The comparison does not
supply an algorithm deciding arbitrary numerical equivalence.

**Diagnostics.** A kernel with strict support deficit can be nonzero
as a module yet null in *every* context by step 7. For two degree-one
maps given by isomorphisms, convolution of their graph histories is the
graph of the composite even if all three presentations differ. A demand
for an unchanged-label transpose across arbitrary shifts already fails
for the fundamental class from $\mathbf L^{d_X}$ to $(X,0)$
when $d_X>0$. Its reverse has budget zero, so the same dimension-$d_X$
cycle is ill-typed.
