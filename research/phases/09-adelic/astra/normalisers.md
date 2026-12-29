# How many scalar normalisers suffice before the field is known?

**P09.14 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Forward local apparatus for [P09.1](controls.md#signature-and-image-tests)
at f08e495. Uses [P09.8](rational.md#from-contraction-to-finite-rank)
at ad6e86e, [P09.11](places.md#place-theorem) at 2c57a1b,
[P09.12](absolute.md#complete-finite-residue-extensions) at e941c55
and [P09.13](extension.md#statement) at 7754df1, in their proposed
scopes. This counts reversible **scalar** boxes for the full additive
commutant test. It is not a lower bound for arbitrary interactions.

## Statement

**Inputs.** Let $A=\mathbb A_F$ for any global field $F$, and
$X=(A,+)$, $Y$ the full group of continuous characters of $X$,
with the evaluation pairing. For the forward experiment allow unitary
normalisers of the translation and modulation families with actions
$x\mapsto ax$, $y\mapsto y\circ a^{-1}$ for units $a$ of $A$.
The observer receives only the closed comparisons of P09.1.
Choice of the boxes may use the local factors as an unordered
family, including their topologies, but neither a global embedding
into the product nor any marked arithmetic point of $F$.

**Output.** Two such boxes can be chosen so the full ring of
continuous additive operators commuting with them is exactly
multiplication by $A$. All finite components can be chosen to be
integer units. In characteristic zero one box suffices. In positive
characteristic one box fails uniformly, even with full completed
controls. The construction permits independent, generic second-box
choices without assigning a name to each place. The pair is an
auxiliary calibration. Retaining it as a marking restricts the
comparison groupoid exactly as in P09.1.

## Reduction to local matrix entries

**⟨1⟩1.** The additive characters separate points, and the continuous
commutant here is the transpose test of P09.1.

**Proof.** By P09.11, Converse and calibrations ⟨1⟩1, the ring has
Chart. Use the additive separation proof of P09.4 at c021705,
Proof ⟨1⟩1 / ⟨2⟩1. P09.1, Ring reconstruction ⟨1⟩3 now applies
with all continuous characters.

**⟨1⟩2.** It suffices to show that for every ordered pair $v,w$
the continuous additive maps $F_v\to F_w$ intertwining the chosen
scalars are zero off the diagonal and are just multiplication on
the diagonal.

**Proof.** Compose a commuting operator with the single-coordinate
inclusion at $v$ and projection at $w$. These maps are continuous
and give the stated intertwinings. If the asserted condition holds,
the operator is coordinatewise multiplication on the finite-support
tuples. These are dense by the restricted product topology. By
continuity every component formula holds on $A$. Evaluating at the
unit shows that the multiplier tuple is an adèle. Conversely every
such multiplication is continuous and commutes with the boxes.

**⟨1⟩QED.** The local test in ⟨1⟩2 proves the desired commutant
identity and, by ⟨1⟩1, P09.1 recovers the ring by evaluation at any
cyclic frame. No frame has to be provided.

## Number fields

**Inputs.** Characteristic zero in the statement.

**Output.** A single unit meets the local test.

**⟨1⟩1.** Continuous additive maps between distinct rational places
vanish. At the same rational place they are linear over its completion.

**Proof.** They are rational-linear by divisibility and absence of
torsion. Use density and continuity at the same place. From a factor
over $p$ use $p^n x\to0$, whereas multiplication by $p^n$ cannot
send a nonzero vector to zero in the limit in any other rational
factor. From infinity to $p$ use $p^{-n}$ instead.

**⟨1⟩2.** For each rational place $w$ one can choose generators
$a_v$ of $F_v$ over $k_w$ for $v\mid w$, pairwise distinct in
minimal polynomial, nonzero at infinity and units at finite places.

**Proof.** Here $k=\mathbb Q$. By P09.13, All arrows ⟨1⟩3, this
is a finite list of finite extensions of $k_w$.

> **⟨2⟩1.** Each finite extension of an infinite field of
> characteristic zero has a single generator.
>
> **Proof.** A finite list of field generators yields exactly the
> degree many distinct embeddings into a common splitting field.
> To see this, extend each embedding along the list by sending the
> next generator to each root of its minimal polynomial with the
> embedded coefficients. There are exactly the step degree many
> distinct roots since the derivative is coprime. A common field
> containing them can be made by finitely many root adjunctions
> and polynomial divisions. In a base vector-space basis a linear
> combination has distinct images under all these embeddings outside
> the finitely many equality hyperplanes. Their defining nonzero
> linear polynomials have a nonzero product. Induction on the number
> of variables, avoiding finitely many roots at each last variable,
> shows it does not vanish on all base tuples. The element so
> obtained has at least the degree many conjugates and thus generates.
>
> **⟨2⟩2.** There are infinitely many such generators of the
> required unit type.
>
> **Proof.** At a finite place multiply a generator by a sufficiently
> small nonzero base scalar and add an arbitrary base unit. This
> gives a local unit by the ultrametric inequality and generates
> the same field. At infinity translate by arbitrary real scalars
> avoiding zero.
>
> **⟨2⟩QED.** Choose successively, avoiding roots of finitely many
> previously used polynomials by ⟨2⟩2.

**⟨1⟩3.** The unit $a=(a_v)$ meets the local test.

**Proof.** Within one rational place apply the minimal polynomial
of the source generator to an intertwiner. At a different target it
acts invertibly by ⟨1⟩2, forcing zero. In the same factor the
intertwiner commutes with every scalar by ⟨1⟩1 and generation, so
is multiplication by its value on one.

**⟨1⟩QED.** Use ⟨1⟩1–3 and Reduction to local matrix entries.
If the two-box signature is fixed take the second box to be identity.

## Function fields

**Inputs.** Characteristic $p$ in the statement.

**Output.** Two integer units suffice, allowing arbitrary separation
of equal residue polynomials by the second.

**⟨1⟩1.** In each $O_v$ choose a unit $a_v$ with a monic irreducible
$P_v\in\mathbb F_p[X]$ such that its residue generates the residue
field, has minimal polynomial $P_v$, and $P_v(a_v)$ is a uniformiser.

**Proof.** Write $p^f$ for the residue field size.

> **⟨2⟩1.** A nonzero residue generator exists.
>
> **Proof.** For $f=1$ use one. Otherwise every proper subfield
> has degree at most $\lfloor f/2\rfloor$ by multiplication of
> degrees. Its elements solve $X^{p^d}-X=0$ at their degree $d$
> (multiplication permutes the nonzero elements, so each nonzero
> element to the group order is one). The sum of the root bounds
> $\sum_{d=1}^{\lfloor f/2\rfloor}p^d$ is less than $p^f$.
>
> **⟨2⟩2.** $P_v'$ is nonzero at that residue.
>
> **Proof.** $P_v$ divides $X^{p^f}-X$, with derivative $-1$.
>
> **⟨2⟩QED.** For any lift $a$ use it if $P_v(a)$ has valuation
> one. Otherwise replace it by $a+\pi_v$. Modulo $\pi_v^2$ the
> polynomial gains $\pi_v P_v'(a)$, which has valuation one by
> ⟨2⟩2.

**⟨1⟩2.** Evaluation $X\mapsto a_v$ identifies the completion of
$\mathbb F_p(X)$ at $P_v$ with $F_v$.

**Proof.** On polynomials, valuation of the image equals the exponent
of $P_v$: the complementary factor reduces nontrivially by the minimal
polynomial. This gives injection, extension to fractions and an isometry
for the matching residue orders. Polynomial values surject onto the
residue field and contain a uniformiser by ⟨1⟩1. Iterated residue
subtraction and division approximate every integer, and inverse powers
give density in the field. Extend by completeness. The image of the
completion is closed and dense.

**⟨1⟩3.** Intertwiners for $a=(a_v)$ are zero for different polynomials,
and for equal polynomials are a scalar times the identification in
⟨1⟩2.

**Proof.** Additive maps are $\mathbb F_p$-linear. The powers
$P_v(a_v)^n$ contract the source, while $P_v(a_w)$ is a unit if
$P_v\ne P_w$. This forces zero by continuity. In the equal case
the intertwiner commutes with the rational scalar action, since
nonzero polynomial actions are invertible, and then with the completed
action by continuity and ⟨1⟩2. Evaluate on one.

**⟨1⟩4.** A second unit $d=(d_v)$ can be chosen to make all off-diagonal
intertwiners vanish.

**Proof.** Require that within each group of equal $P_v$, the $d_v$
be distinct after the identification in ⟨1⟩2. There are countably
many places and uncountably many units, for instance the expansions
$1+\sum_{j\ge1}\epsilon_j P_v(a_v)^j$ for binary digits $\epsilon_j$.
This selection needs no arithmetic relation between the local fields.
Alternatively choose the digits by independent fair bits. Two infinite
sequences coincide with probability at most $2^{-N}$ for every $N$.
The union of the collision events for countably many pairs has
probability zero. For any successful choice, a nonzero scalar times
the identification in ⟨1⟩3 cannot intertwine distinct $d$ values.

**⟨1⟩QED.** Diagonal entries remain every multiplication by ⟨1⟩3,
and ⟨1⟩4 kills all other entries. Apply Reduction to local matrix
entries. The auxiliary scalars can destroy symmetries of a marked
presentation. They carry no choice of diagonal field.

## One-box obstruction

**Inputs.** Only one unit $a$ is retained and the same full additive
commutant is required. Suppose a global function field has more than
$p+1$ places with residue $\mathbb F_p$.

**Output.** For every $a$ that commutant is noncommutative. Such
fields exist for every $p$, in an unbounded family of polynomial
presentations.

**⟨1⟩1.** An algebraic $a_v$ over $\mathbb F_p$ at such a place
already gives a noncommutative commutant.

**Proof.** Every finite subfield embeds under reduction since its
nonzero elements have finite order. Thus $a_v\in\mathbb F_p$.
On the integer ring take the additive projection to the constant
residue lift in $\mathbb F_p$. Extend by the coefficient of degree
zero on Laurent expansions in a chosen uniformiser. These expansions
exist and are unique by successive residue subtraction and division,
and are additive since the residue lifts form a field here. This
continuous projection and multiplication by the uniformiser do not
commute (test on one) and both commute with $a_v$. Extend by zero
on every other factor.

**⟨1⟩2.** For transcendental $a_v$, the formal rational field in the
one operator acts through a completion at one of $p+1$ possible
places, with finite positive local dimension.

**Proof.** If the valuation is negative, use the inverse parameter
at infinity. Otherwise use the linear polynomial $X-\bar a_v$,
with $\bar a_v\in\mathbb F_p$. Its value is nonzero and contracts.
In either case apply P09.8, From contraction to finite rank
⟨1⟩1–5 with $R'=F_v,C'=O_v$, the parameter $a_v$ or $a_v^{-1}$
and the indicated uniformising polynomial of the rational base.
The field has no proper open ideal since it is nondiscrete. The
polynomial ring preserves $O_v$, and the rational action is unital
by transcendence.

**⟨1⟩3.** Repetition of the rational type forces noncommutativity.

**Proof.** If any dimension in ⟨1⟩2 exceeds one, two noncommuting
matrix units in that factor commute with the scalar. Otherwise a
repeated type gives two one-dimensional factors over the same
completion, with $a$ the same formal scalar. A nonzero linear map
from the first to the second, extended by zero, and projection to
the first do not commute. All maps are continuous in the finite-basis
topologies. The count of places forces repetition unless ⟨1⟩1
already applies.

**⟨1⟩4.** For every $m\ge1$ with $p\nmid m$ the field defined by
$$
 y^p-y=(t^p-t)t^m
$$
over $\mathbb F_p(t)$ has at least $p^2>p+1$ such places.

**Proof.** Write $g(t)=(t^p-t)t^m$.

> **⟨2⟩1.** The polynomial in $y$ is irreducible.
>
> **Proof.** A rational root would have a pole at infinity and
> $y^p-y$ would have pole order divisible by $p$, whereas $g$ has
> pole order $p+m$. In a field containing one root the roots are
> its translates by $\mathbb F_p$. A monic factor of degree
> $0<j<p$ over the base would have next coefficient equal to
> $-j$ times that root plus a base constant. This gives a rational
> root, already excluded.
>
> **⟨2⟩2.** Every pair $a,b\in\mathbb F_p$ gives a distinct
> degree-one place.
>
> **Proof.** Put $t=a+s$ and
> $y=b-\sum_{i\ge0}g(a+s)^{p^i}$ in $\mathbb F_p((s))$. The sum
> converges since $g(a+s)$ has positive valuation. Frobenius and
> cancellation give the required equation. This is a field embedding
> by ⟨2⟩1 and transcendence of $a+s$. Its image contains $s$ and
> is dense by truncation. Different pairs are detected by the
> residues of $t,y$.
>
> **⟨2⟩QED.** There are $p^2$ pairs, and $p^2>p+1$ for every prime.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the stated obstruction and ⟨1⟩4
makes it nonvacuous. The two-box theorem is therefore sharp for
this commutant protocol, even with arbitrary local scalar choices.
The argument does not count the underlying displacement controls.

## Boundary and comparison

**Inputs.** Two successful calibrations on a common translation and
dual group, or on groups identified by an additive isomorphism
preserving evaluation.

**Output.** On forgetting the box markings, the surviving local
object is the multiplication algebra acting on its rank-one module.
A replacement of the boxes is admissible at this stage exactly when
it has the same recovered commutant after transport.

**⟨1⟩1.** Replacing a successful pair on the same ring by another
successful pair leaves that algebra unchanged.

**Proof.** Both commutants equal the multiplication operators by
the local test. Conversely equality after transport is necessary
for a change identifying the embedded algebras and sufficient by
the module calculation in P09.1, Comparisons ⟨1⟩2, dropping only
the two named intertwinings.

**⟨1⟩QED.** Conjugations compose and the middle identifications
cancel. In particular switching pairs twice between the same
presentations changes no field or line. The extra readings of the
boxes themselves are preserved only by the marked comparisons.
Physical unitary normalisations and finite refinements are additional
claims.
