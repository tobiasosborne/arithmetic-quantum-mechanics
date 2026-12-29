# Can a hidden line bundle survive cancelling two and three copies?

**P03.11 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Completion of `P03.address@1`. Depends on [P03.10](qubits.md) at
`7ca8ac4`, steps 1–8 and their dependencies. No finiteness,
Noetherian, local or freeness hypothesis on the scalar ring. The rank
one modules in the proof need not be free at the outset.

## Contract

**Inputs.** The law and gauges of P03.10, with its algebraic hypotheses
to be tested. The threshold is *one* rectangular multiplication of the
same symmetric product in two and three copies. Independent unrelated
matrices, a count of addresses or the two adjoint rings alone are not
the input here.

**Output.** The law recovers $(V,U,m,D)$ up to a simultaneous product
isomorphism $(\alpha,\beta)$ with $\beta^\vee D'=D$. A match gives its
canonical class modulo $(u\alpha,u^2\beta)$ with $u\in(R')^\times$.
All such maps lift. The complete remaining ambiguity consists of independent
row and column basis changes, the dual sign and the carrier freedom of
P03.10 step 7. A necessary and sufficient image criterion is given in
step 7. For finite sets it terminates. The result uses actual product
isomorphisms, with the specified scalar quotient, no Morita equivalence
as a substitute for the product. In particular with full dual the law
recovers all presentations of [P03.4](projective.md) at `4ab6030`
with the same polarized isomorphisms. That application adds the
hypotheses and source inputs of P03.4.

## Proof

**⟨1⟩1.** Choose full matrix units $(e_{ij})$ of size two and
$(f_{ij})$ of size three with respective diagonal sums one in the
two intrinsic noncommutative rings acting on the two input ports.
In model coordinates put
\[
             P=e_{11}R^2,\qquad Q=f_{11}R^3 .
\]
Then $P,Q$ are summands of the displayed free modules, locally free of
rank one, and $P^{\otimes2}\cong R$, $Q^{\otimes3}\cong R$.

**Proof.** Work with either size $l$ and write $e$ for the matrix units
and $P$ for the first image. Idempotents split by the complementary
idempotent. The direct sum map $P^{\oplus l}\to R^l$ sends
$(p_i)\mapsto\sum e_{i1}p_i$ with inverse $v\mapsto(e_{1i}v)_i$.

> **⟨2⟩1.** Around every maximal ideal one vector generates $P$ freely.
>
> **Proof.** Reduce the direct sum decomposition modulo that maximal
> ideal. The first summand has dimension one. Lift a nonzero vector
> there to $p\in P$. The matrix with columns $e_{i1}p$ has nonzero
> determinant modulo the ideal. On inverting that determinant it gives
> a basis by the adjugate formula. Applying $e_{11}$ shows $p$ freely
> generates $P$ there.
>
> **⟨2⟩2. QED.** The multilinear determinant with columns $e_{i1}p_i$
> induces $P^{\otimes l}\to R$, an isomorphism at every maximal ideal
> by ⟨2⟩1. A module map with this property is an isomorphism. Indeed
> localisation preserves kernels and cokernels by clearing denominators,
> and a nonzero element survives at a maximal ideal containing its
> proper annihilator. This proves both asserted isomorphisms.

**⟨1⟩2.** On the first diagonal corners the recovered product is
\[
  \mu:(V\otimes_R P)\times(V\otimes_R Q)\longrightarrow
                 U\otimes_R P\otimes_R Q,\qquad
  \mu(v\otimes p,w\otimes q)=m(v,w)\otimes p\otimes q .
\]
It generates the entire output corner and has trivial radical on each side.

**Proof.** The splitting maps of step 1 tensor with every module.
In the model this gives exactly the induced array actions of P03.10
step 4 on the output. The formula holds by ordinary matrix multiplication
in each component. Generation follows from generation by $m$. For a
radical element on the first corner, pair with each other second-side
corner by applying $f_{j1}$ to the second argument. The corresponding
output is the same operation on a zero product. Thus it pairs to zero
against the entire second port, forcing zero. Exchange the sides for
the other radical.

**⟨1⟩3.** If there is an additive isomorphism
$j:V\otimes P\to V\otimes Q$ such that $\mu(v',j w')$ is symmetric in
$v',w'$, then $j=1_V\otimes h$ for a unique isomorphism $h:P\to Q$.

**Proof.** All tensor products in this proof are over $R$.

> **⟨2⟩1.** $j$ is $R$-linear.
>
> **Proof.** For $a\in R$, symmetry and bilinearity give
> $\mu(v',j(aw'))=\mu(aw',jv')=a\mu(v',jw')$. Use step 2's radical
> assertion.
>
> **⟨2⟩2.** There is a finite list $p_l\in P,\lambda_l\in P^*$ with
> $\sum_l\lambda_l(p_l)=1$, where star denotes the $R$-linear dual.
>
> **Proof.** Express the first standard vector of $R^2$ by the direct
> sum isomorphism in step 1 and take its first coordinate.
>
> **⟨2⟩3.** For any fixed $\rho\in Q^*$ and $p\in P$ the endomorphism
> $d_p(v)=(1\otimes\rho)j(v\otimes p)$ is multiplication by a scalar.
>
> **Proof.** Use symmetry at $v\otimes p_l,w\otimes p$ and contract the
> output by $\lambda_l\otimes\rho$. Sum over $l$ to obtain
> \[
>      m(v,d_p w)=m\left(w,\sum_l\lambda_l(p)d_{p_l}v\right).
> \]
> By symmetry and (S) both endomorphisms are equal and belong to $R$.
> This argument never asserts that an adjoint ring commutes with
> localisation.
>
> **⟨2⟩4.** There is a unique $h:P\to Q$ with $j=1_V\otimes h$.
>
> **Proof.** In ⟨2⟩3 use the three coordinate functionals on $Q$
> inherited from $R^3$. Their scalars are unique by faithfulness of
> $V$ and depend $R$-linearly on $p$. Their vector is fixed by $f_{11}$
> since the image of $j$ is in the corner, again by faithfulness
> coordinate by coordinate. This gives $h$ and the equality on pure
> tensors, hence on the entire module.
>
> **⟨2⟩5. QED.** The inverse $j^{-1}$ symmetrises the reversed product
> by substitution. The same argument gives $h':Q\to P$. Both composites
> act as identity after tensoring with $V$, so their coordinate matrices
> give the identity on the summands by faithfulness. Thus $h'=h^{-1}$.

**⟨1⟩4.** Whenever a choice of matrix units admits such a $j$, the two
systems of units can be brought to the standard ones by independent
$\mathrm{GL}_2(R)$ and $\mathrm{GL}_3(R)$ changes. In those coordinates
$j$ acts by one scalar unit.

**Proof.** Steps 1 and 3 give
$P\cong P^{\otimes3}\cong Q^{\otimes3}\cong R$ using
$P^{\otimes2}\cong R$. Hence both lines are free. Choose generators and
use the columns of step 1 to obtain bases in which the matrix units are
standard. The last assertion follows by step 3. The relatively prime
multiplicities remove the possible line ambiguity.

**⟨1⟩5.** The product and character subgroup from any successful choice
are isomorphic to the original ones.

**Proof.** Take the corner product $(v',w')\mapsto\mu(v',j w')$ with
output the span of its values. Take as dual subgroup the restrictions
of the recovered output characters. After step 4 this is $m$ multiplied
by one unit on $U$, and the restrictions are exactly $D$. Row and
column changes preserve the original $D^{2\times3}$ by its scalar
stability and the inverse changes. Multiplication by the corner unit
also preserves $D$. Thus the stated isomorphism respects both data.

**⟨1⟩6.** The fibre of each isomorphism is the one stated in the contract.

**Proof.** Transport the standard units of the source and its standard
symmetrising identification by an array match from P03.10 step 7.
Steps 1–4 apply on the target. Correct its two systems by row and
column changes. Now the diagonal units force the match to preserve
each summand. The other units force one additive isomorphism on every
row and one on every column. Generation gives one common output map
on every matrix entry. The transported identification between the two
input isomorphisms is a scalar unit by step 4. Correct it by a scalar
column change. This leaves precisely a componentwise product
isomorphism, preserving the dual subgroups by step 5. Conversely any
such product isomorphism lifts entry by entry with the dual rule of
P03.10 step 7. Two lifts are in the same array orbit exactly when they
differ by a common unit on the two input sides. Indeed a row matrix acting
by the same endomorphism in every coordinate must be scalar by testing
pure inputs and using faithfulness, and the same holds on columns.
The output then acts by its square. Conjugation of the intrinsic adjoint
ring transports all matrix operations, so the quotient commutes with
composition, units and dual signs. The remaining projective unitaries
are precisely those in P03.10 step 7.

**⟨1⟩7.** There is a necessary and sufficient image test without
supplying hidden factors.

**Proof.** Run P03.10 steps 2–6. Require the stated ring distinction
(or try the three possible role pairs and both orders), then full matrix
units and a symmetrising identification as above. Form the corner groups,
their product and character subgroup. Check generation, radical, (S),
(U), separation and stability. Require the reconstructed rectangular
array to give the entire measured tricharacter up to the recovered
address isomorphisms, sign and P03.10 carrier equivalence. When the full
dual is specified require equality to it. These are intrinsic tests on
sets and group operations. In the finite case enumerate all candidates.
A forward model passes using its own units, and a passing test builds
a model by definition of the array and qubit rays. Steps 5–6 give
independence and all matches, not just a successful search.

**⟨1⟩8. QED.** Steps 1–7 give recovery and exact ambiguity. To apply
P03.4 to full section groups even when infinite, use P03.3 step 1 for
(S) and (U). A section multiplying all generating sections to zero is
zero by testing a local generator, hence the radical condition holds.
All other section and projective hypotheses are precisely those in
P03.4. No cardinality maximisation from P03.2 enters this inference.

## Comparison with the finite-register construction

**P03.11, adapter assertion.** On finite products accepted by P03.4 the two
signatures give canonically equivalent groupoids after removing their
explicit kernels over polarized isomorphisms.

**Inputs.** Use P03.3 step 10 at `0e33475`, P03.4 step 7 at
`4ab6030` and the full dual in P03.10.

**Output.** Recover the same $m$ and the same isomorphism classes
of pullbacks. No unitary identification of the physical carriers or
free conversion of states is asserted.

**⟨1⟩1.** Decoding either law and preparing the other from the decoded
product is well-defined up to physical matches.

**Proof.** P03.3 and step 6 above lift every product isomorphism,
and (E) holds for the section groups by P03.2 step 1. In both signatures
decoding a forward preparation returns its product up to those matches.

**⟨1⟩2.** On matches the two round trips are identity modulo their
respective kernels.

**Proof.** Both quotients map bijectively to the same product
isomorphisms modulo $(u,u^2)$, with ordinary composition there.
P03.4 step 7 identifies the latter with polarized scheme isomorphisms.
Two composites, including a change of copy basis followed by its
inverse, give the same comparison on this quotient.

**⟨1⟩3. QED.** The constructions give the equivalence via the common
groupoid. Choosing representatives in either direction gives inverse
isomorphisms after decoding, with the two triangle identities since
both sides act identically on the common groupoid. The conversion
requires measurement tables and fresh preparations. Its costs are
the respective dimensions and addresses of P03.4 and P03.10.

## Boundary

With $D$ a proper subgroup, geometric isomorphisms need not preserve
the choice. To retain all of them choose the full dual, or use comparisons
on the decoded product forgetting $D$. With no symmetry requirement on
the corners, step 3 would have no hypothesis forcing $P$ and $Q$ to
agree. The conclusion depends on the specified two-port incidence and
the third character port.
